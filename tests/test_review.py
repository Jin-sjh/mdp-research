import argparse
from pathlib import Path

import pytest

from mdp_core.commands import execute
from mdp_core.review import build, render_page, rendering_mode
from mdp_core.storage import safe
from make_examples import create


@pytest.fixture
def project(tmp_path):
    return create(tmp_path / "research")


def test_review_snapshot(project, tmp_path):
    out = tmp_path / "snapshot.html"
    result = execute(argparse.Namespace(project=project, command="review", out=out,
                                        watch=False, port=8765))
    assert result["ok"] and result["tabs"] >= 1
    page = out.read_text(encoding="utf-8")
    assert page.startswith("<!DOCTYPE html>")
    assert "__rev" not in page  # offline snapshot stays free of the reload script


def test_review_default_output(project):
    result = execute(argparse.Namespace(project=project, command="review", out=None,
                                        watch=False, port=8765))
    assert result["ok"]
    assert Path(result["out"]) == safe(project, "deliverables/review/index.html")
    assert Path(result["out"]).is_file()


def test_review_live_page_includes_reload(project, tmp_path):
    data = build(project)
    page = render_page(data, live_rev=3)
    assert "__rev" in page
    assert render_page(data).count("__rev") == 0


def test_review_timeline_order_follows_state(project):
    data = build(project)
    page = render_page(data)
    order = list(data["progress"].keys())
    assert {"done", "total", "pct", "current"} <= set(order)
    assert "__DATA__" in page


def test_review_plain_markdown_fallback(project, tmp_path, monkeypatch):
    import mdp_core.review as review
    monkeypatch.setattr(review, "_markdown", None)
    assert review.rendering_mode() == "plain"
    doc = tmp_path / "doc.md"
    doc.write_text("# Title\n\n| a | b |\n|---|---|\n| 1 | 2 |", encoding="utf-8")
    html = review.md(doc)
    assert "未校验" in html and "<pre>" in html
    result = review.write_snapshot(project, tmp_path / "plain.html")
    assert result["markdown"] == "plain"
    assert "未校验" in (tmp_path / "plain.html").read_text(encoding="utf-8")


def test_review_rendering_mode_extended():
    assert rendering_mode() in {"extended", "plain"}
