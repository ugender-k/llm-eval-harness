# 3. The AWS reference run

Code: `infra/aws/main.tf`, `infra/aws/bootstrap.sh`, `infra/aws/run.sh`, `infra/aws/job.sh`, `infra/aws/pack.py`.

The reference model is too large to serve comfortably on the Mac, so it gets a GPU instance that exists for one run. The hard parts are getting a GPU at all, fitting the model on it, and being sure it is gone afterwards.

Three sessions have run. The first finished the reference model's quality and safety runs ([chapter 11](11-reference-model.md)). The second produced nothing usable (see "What two sessions taught"). The third, in Ohio, ran the other models and every speed test ([chapter 12](12-speed-and-cost.md)). The memory arithmetic below is worked from published model configs, not from measurements.

## Four different ways to be told no

| Gate | Question | Scope | How it fails |
|---|---|---|---|
| Offering | Does this zone have this instance type at all? | Zone | "Unsupported" |
| Quota | May your account run this many vCPUs of it? | Account and region | `VcpuLimitExceeded` |
| Capacity | Is a physical machine free right now? | Zone, changes by the minute | `InsufficientInstanceCapacity` |
| Credits | Who pays for it? | Account, with programme terms | It does not fail. You get a bill |

Passing one says nothing about the next.

- **Offering.** Terraform reads `aws_ec2_instance_type_offerings` and only considers subnets in zones that list the type. Picking the first default subnet works for a small CPU instance and fails unpredictably for a GPU.
- **Quota.** GPU families have their own quota, "Running On-Demand G and VT instances", with a documented default of 0. It is counted in vCPUs, not instances: a quota of 4 allows one 4-vCPU instance and refuses an 8-vCPU one with the same GPU. An increase is a request that someone reviews, so ask days ahead.
- **Capacity.** Quota is permission, not a reservation. If a zone is full, set `AVAILABILITY_ZONE` to another one that offers the type, or wait. From 2026-12-28 to 31 every attempt in Mumbai was refused, for `g6e.xlarge`, `g6e.2xlarge` and `g7.2xlarge`. Ohio had a `g7.2xlarge` on the first try. `get-spot-placement-scores` had hinted at it: 1 out of 10 for Mumbai, 9 for Ohio. The score is meant for Spot, so treat it as a hint. Each region has its own quota, so ask for a second region early. AWS reports this as a server error (500), which Terraform's AWS provider silently retries 25 times by default: the first attempt looked like a slow start for 30 minutes. `max_retries = 4` in `main.tf` makes it fail within a minute.
- **Credits.** Credits pay for usage after it happens. They do not raise a quota, and they do not stop spending when they run out. Check the programme's terms for excluded services.

Read-only checks to run yourself before the first attempt (use a different `--region` if you change `REGION`):

```bash
aws service-quotas list-service-quotas --service-code ec2 --region ap-south-1 \
  --query "Quotas[?contains(QuotaName, 'G and VT')].[QuotaName,Value]" --output table

aws ec2 describe-instance-type-offerings --location-type availability-zone --region ap-south-1 \
  --filters Name=instance-type,Values=YOUR_TYPE --query 'InstanceTypeOfferings[].Location'
```

`instance_type` and `model` have no default in Terraform. The first decides the bill and the second decides what the report means, so both should be deliberate choices.

## Will it fit? GPU memory arithmetic

Three things share the memory: weights, KV cache, and overhead (CUDA context, activations, compiled graphs).

**Weights** are parameters times bytes per parameter: 2 for bf16, about 0.5 for 4-bit plus some for scales and unquantised layers.

**KV cache** per token, for a model with standard attention:

```
bytes/token = 2 (K and V) x layers x kv_heads x head_dim x bytes per value
```

Use `kv_heads`, not attention heads. Grouped-query attention shares each K/V head among several query heads, which is why the cache is smaller than the hidden size suggests.

Two examples from published configs, chosen because the numbers are public. They are not a recommendation for the reference model.

| | Qwen2.5-7B | Qwen2.5-14B |
|---|---|---|
| Parameters | 7.62 B | 14.77 B |
| Weights in bf16 | 15.2 GB = 14.2 GiB | 29.5 GB = 27.5 GiB |
| Layers, KV heads, head dim | 28, 4, 128 | 48, 8, 128 |
| KV bytes per token | 2x28x4x128x2 = 56 KiB | 2x48x8x128x2 = 192 KiB |

Take a 24 GiB GPU, let the server use 90% (21.6 GiB), and assume 1.5 GiB of overhead:

- **7B:** 21.6 - 14.2 - 1.5 = 5.9 GiB for KV. Divided by 56 KiB, that is about 110,000 tokens, or 26 sequences at the full 4,096-token limit.
- **14B:** the weights alone exceed the card. It needs a bigger GPU, several GPUs, or a quantised checkpoint.

So "the weights fit" is not the whole question. A model that leaves 1 GiB for KV will load, then queue almost everything under load. Models with sliding-window attention (Gemma 3 is one) need less than this formula says, so treat it as an upper bound for them.

**The precision trap.** If the reference only fits when quantised, the report compares a quantised large model with bf16 small ones. That can be a fair practical question, but it must be labelled. `PRECISION` is the dtype passed to vLLM. For a pre-quantised checkpoint, set `PRECISION_LABEL` as well, so the results say what really ran.

## Teardown is layered because each layer has a hole

An idle GPU costs the same as a busy one. Three mechanisms remove it, and they fail for different reasons.

| Layer | Where it runs | Covers | Does not cover |
|---|---|---|---|
| `trap teardown EXIT` in `run.sh` | Your Mac | Success, errors, Ctrl-C, `kill`, a half-failed `apply`, about ten minutes without network (`destroy` is retried) | `kill -9`, power loss, a longer outage, expired credentials |
| systemd timer, default 2 h | The instance | A dead or disconnected Mac | User data that never ran, a hung OS |
| `instance_initiated_shutdown_behavior = "terminate"` | EC2 | Turns the timer's power-off into termination | Nothing by itself: it only acts when the OS shuts down |

The second and third are one mechanism in two halves. With the EC2 default, `stop`, the timer would leave a stopped instance whose disk still bills. With `terminate` and `delete_on_termination`, instance and disk both go. The free security group and key pair remain until `terraform destroy`.

Details that matter:

- **The trap is armed before `apply`.** Apply can create the instance and then fail. A trap set after it would miss exactly that case.
- **The timer is the first thing bootstrap does.** If the driver check or image pull fails, the limit is already running. `run.sh` also refuses to continue until it sees the timer active over SSH, which covers user data that never ran.
- **The container has no restart policy.** A crash loop looks like slow startup. A container that stays dead is noticed within seconds, its logs are printed, and teardown starts.
- **"Destroyed" is checked, not assumed.** After `destroy`, the script searches by tag for instances, volumes, security groups and key pairs. If a query fails it prints `UNCONFIRMED` and exits non-zero. An API error is not an empty list.
- **`run.auto.tfvars.json` marks unfinished business.** It is written before apply and removed only after that check. While it exists a new run is refused, and `bash infra/aws/run.sh destroy` has every variable it needs.

If all three fail together, only a person notices. A billing alarm is the usual fourth layer. It needs account-level setup, so it is left to you.

## Security choices

- The only open port is SSH, from one `/32`. vLLM has no authentication, so it is published on the instance's loopback, where the tests also run. If the Mac's public address changes during a run, `run.sh` adds the new `/32`.
- **Ungated models only.** User data can be read from inside the instance and is stored in Terraform state, so a token there leaks twice. The safest handling is to have no token. Supporting a gated model later means passing the token over SSH stdin at run time.
- IMDSv2 is required with a hop limit of 1, so a process in the bridged container should not reach instance metadata. The instance has no IAM role either.
- The SSH key is generated per run and deleted after a confirmed teardown. The host key is trusted on first connection, which is a small accepted risk for a machine that lives an hour or two.
- Model id and revision are pattern-checked because they are written into a root shell script.

## Running it

```bash
CONFIRM_SPEND=yes INSTANCE_TYPE=... MODEL=org/name MODEL_REVISION=<commit> \
  HOURLY_USD=<price you looked up> bash infra/aws/run.sh
```

`CONFIRM_SPEND=yes` is the approval: there is no second prompt. Outputs go to `runs/aws/<label>/`, including `vllm-metrics.txt`, a snapshot of the server's own histograms. They stay apart from the Mac's runs, which use the same labels.

## Several models, one machine

Latency and cost only compare on the same hardware. `LOCAL_MODELS` uploads merged checkpoints and runs each one after the reference, on the same instance with the same vLLM flags:

```bash
LOCAL_MODELS="base=<dir> lora-s0=models/gemma-3-1b-squad-lora-s0" LOCAL_REVISION=<base commit> ...
```

- **Uploading is paid time.** At 41 Mbps, a 2 GB model takes about 6.5 minutes. The first session got 0.3 MB/s, which makes it two hours. `pack.py` sends a 178 MB pack instead and rebuilds the models on the instance, checked by hash (`PACK=dir`).
- **The upload starts while the instance is still downloading the reference**, and the tests start only after it ends.
- **Copying weights also solves gating.** Base Gemma 3 is gated, and this way no token reaches the instance.
- **Every label is one container.** The old one is removed before the next starts, so no two models share the GPU.

## What two sessions taught

Both failures came from the same design: the Mac sent every test request through an SSH tunnel, so the run was only as reliable as the Mac's connection.

| Session | What happened | Change |
|---|---|---|
| 1 | The upload was far slower than measured beforehand. A manual workaround ended the session after the reference | `pack.py` |
| 2 | The Mac lost its connection. 397 of 500 requests failed, the run stopped, and `destroy` failed too because AWS was unreachable. The Mac came back on another address, which the firewall refused | Tests run on the instance |

Now `run.sh` uploads the harness and starts `job.sh` detached from SSH. After that the Mac only copies results back and destroys the instance.

- **Starting must be repeatable.** SSH can drop after the job starts but before it says so. The job starts only if `mkdir started` succeeds, and `mkdir` succeeds once, so a retry is harmless.
- **"No connection" is not "failed".** The loop on the Mac ends when the job writes its exit code, or when the time limit passes. A failed SSH call is just retried.
- **Results are copied on every poll.** The shutdown timer deletes the disk, so a result that exists only there can still be lost.
- **A new address gets its own firewall rule through the API.** A second `terraform apply` could replace the instance, for example if a newer AMI had appeared.
- **Failures stay separate.** One failed request marks its model as failed, and the next model still runs.
- **`SKIP_MODEL=yes` still load-tests the first model.** Session 1 timed it through the tunnel, so those timings include the internet path and cannot be compared with timings taken on the instance.

`tests/test_aws_run.py` uses a local directory as the instance. `job.sh`, `rsync` and the harness really run, against a fake model server. The tests drop the connection, change the address, fail a model, fail `destroy` and pass the time limit. A rehearsal with real SSH to an Ubuntu 24.04 container, the real pack and all six suites also passed with two forced disconnections. Neither can check AWS, the GPU or vLLM, and the new flow has not yet run on AWS.

`infra/aws/iam-policy.json` lists the permissions this needs. It refuses any other instance type, and refuses to terminate instances without this project's tag. Dry runs confirm that it allows this instance type, the security group and the key pair, and refuses another type. Terminating worked in both sessions.

## Check yourself

1. Your quota is 8 vCPUs and apply fails with `InsufficientInstanceCapacity`. Would a quota increase help?
2. Why would the timer be nearly useless with shutdown behaviour `stop`?
3. How many KV bytes per token does a model with 32 layers, 8 KV heads and head dim 128 need in bf16? (128 KiB)
