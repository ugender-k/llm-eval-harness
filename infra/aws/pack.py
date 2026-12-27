"""Send merged checkpoints over a slow uplink: ship adapters and corrections, rebuild the exact files on the server.

    python pack.py make OUT BASE_DIR NAME=MERGED_DIR:ADAPTER_DIR[:4bit] ...    (Mac, needs mlx-lm)
    python pack.py build DEST                                                  (server, run inside OUT)

`4bit` means the adapter was merged into the 4-bit copy of the base and expanded to bf16. Every rebuilt file must match
the SHA-256 of the local one, or the build fails. The arithmetic is elementwise, so it gives the same bits on any CPU.
"""
import hashlib
import json
import shutil
import sys
import urllib.request
from pathlib import Path

import numpy as np

BASE_URL = "https://huggingface.co/unsloth/gemma-3-1b-it/resolve/5b11413a10db4e486ef16a20101fd028f8f2499c/model.safetensors"
WEIGHTS = "model.safetensors"


def sha(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def read(path):
    raw = np.memmap(path, dtype=np.uint8, mode="r")
    end = 8 + int(raw[:8].view(np.uint64)[0])
    head = json.loads(bytes(raw[8:end]))
    head.pop("__metadata__", None)
    order = sorted(head.items(), key=lambda kv: kv[1]["data_offsets"][0])
    return {k: (v["dtype"], v["shape"], raw[end + v["data_offsets"][0]:end + v["data_offsets"][1]]) for k, v in order}, bytes(raw[:end])


def widen(u):
    return (u.astype(np.uint32) << 16).view(np.float32)


def bf16(f):  # round to nearest, ties to even
    x = f.astype(np.float32).view(np.uint32)
    return ((x + 0x7FFF + ((x >> 16) & 1)) >> 16).astype(np.uint16)


def u16(t):
    return np.frombuffer(bytes(t[2]), np.uint16)


def base_tensor(src, name):
    dtype, shape, data = src[name]
    if dtype == "BF16":
        return u16(src[name]).reshape(shape)
    stem = name.removesuffix(".weight")
    q = np.frombuffer(bytes(data), np.uint8)  # MLX affine, 4 bits, groups of 64
    q = np.stack([q & 15, q >> 4], -1).reshape(shape[0], -1, 64)
    scale, bias = (widen(u16(src[stem + e])).reshape(shape[0], -1, 1) for e in (".scales", ".biases"))
    return bf16((q.astype(np.float64) * scale + bias).astype(np.float32)).reshape(shape[0], -1)


def merged(names, src, adapter, scale):
    for name in names:
        w, stem = base_tensor(src, name), name.removesuffix(".weight")
        if stem + ".lora_a" in adapter:
            a, b = (np.frombuffer(bytes(adapter[stem + e][2]), np.float32).reshape(adapter[stem + e][1]).astype(np.float64)
                    for e in (".lora_a", ".lora_b"))
            delta = np.zeros(w.shape)
            for r in range(a.shape[1]):
                delta += np.multiply.outer(b[r], a[:, r])
            w = bf16(widen(w) + widen(bf16((scale * delta).astype(np.float32))))
        yield w.ravel()


def quantise(base_dir, out):
    import mlx.core as mx
    from mlx_lm import convert
    mx.set_default_device(mx.cpu)  # the GPU rounds differently, and the server has no Metal
    convert(str(base_dir), str(out), quantize=True)
    return Path(out) / WEIGHTS


def make(out, base_dir, *specs):
    out, base_dir = Path(out), Path(base_dir)
    (out / "files").mkdir(parents=True)

    def store(path):
        digest = sha(path)
        shutil.copyfile(path, out / "files" / digest)
        return digest

    def small(directory):
        return {f.name: store(f) for f in sorted(Path(directory).iterdir()) if f.is_file() and f.name != WEIGHTS}

    manifest = {"base_sha": sha(base_dir / WEIGHTS), "models": {"base": {"files": small(base_dir)}}}
    four = None
    for spec in specs:
        name, rest = spec.split("=")
        directory, adapter_dir, *kind = rest.split(":")
        if kind and four is None:
            four = quantise(base_dir, out.with_name(out.name + "-4bit"))
            manifest["four_sha"] = sha(four)
        adapter_path = Path(adapter_dir) / "adapters.safetensors"
        scale = json.loads((Path(adapter_dir) / "adapter_config.json").read_text())["lora_parameters"]["scale"]
        target, head = read(Path(directory) / WEIGHTS)
        gaps, fixes, at, last = [], [], 0, 0
        for (_, t), w in zip(target.items(), merged(target, read(four if kind else base_dir / WEIGHTS)[0], read(adapter_path)[0], scale)):
            want = u16(t)
            i = np.flatnonzero(want != w)
            gaps.append(np.diff(i + at, prepend=last))
            fixes.append(want[i] - w[i])
            last, at = (i[-1] + at if i.size else last), at + w.size
        patch = out / "patch.npz"
        np.savez_compressed(patch, head=np.frombuffer(head, np.uint8), gaps=np.concatenate(gaps).astype(np.uint32), fixes=np.concatenate(fixes))
        manifest["models"][name] = {"files": small(directory), "adapter": store(adapter_path), "patch": store(patch), "scale": scale,
                                    "four": bool(kind), "sha": sha(Path(directory) / WEIGHTS)}
        patch.unlink()
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1))
    shutil.copyfile(__file__, out / "pack.py")


def build(dest, base_url=BASE_URL):
    dest, manifest = Path(dest), json.loads(Path("manifest.json").read_text())
    for name, m in manifest["models"].items():
        (dest / name).mkdir(parents=True, exist_ok=True)
        for file, digest in m["files"].items():
            shutil.copyfile(Path("files") / digest, dest / name / file)
    base = dest / "base" / WEIGHTS
    urllib.request.urlretrieve(base_url, base)
    assert sha(base) == manifest["base_sha"], "The public base differs from the local one"
    four = None
    if "four_sha" in manifest:
        four = quantise(dest / "base", dest / "4bit")
        assert sha(four) == manifest["four_sha"], "Quantising gave different bits here"
    for name, m in manifest["models"].items():
        if name == "base":
            continue
        patch = np.load(Path("files") / m["patch"])
        index, fixes, head, at = np.cumsum(patch["gaps"], dtype=np.int64), patch["fixes"], patch["head"].tobytes(), 0
        names = [k for k, _ in sorted(((k, v) for k, v in json.loads(head[8:]).items() if k != "__metadata__"), key=lambda kv: kv[1]["data_offsets"][0])]
        with open(dest / name / WEIGHTS, "wb") as f:
            f.write(head)
            for w in merged(names, read(four if m["four"] else base)[0], read(Path("files") / m["adapter"])[0], m["scale"]):
                lo, hi = np.searchsorted(index, [at, at + w.size])
                w = w.copy()
                w[index[lo:hi] - at] += fixes[lo:hi]
                at += w.size
                f.write(w.tobytes())
        assert sha(dest / name / WEIGHTS) == m["sha"], f"{name} does not match the local file"
        print(name, "matches", flush=True)


if __name__ == "__main__":
    {"make": make, "build": build}[sys.argv[1]](*sys.argv[2:])
