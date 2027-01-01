import xml.etree.ElementTree as ET
from pathlib import Path

from scripts.make_chart import draw


def test_published_chart_matches_the_published_results():
    svg = draw()
    ET.fromstring(svg)
    assert Path("results/chart.svg").read_text() == svg, "run python scripts/make_chart.py"
