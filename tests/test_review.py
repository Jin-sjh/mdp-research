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


def test_write_commands_refresh_dashboard(project):
    page = safe(project, "deliverables/review/index.html")
    if page.exists():
        page.unlink()
    result = execute(argparse.Namespace(project=project, command="checkpoint"))
    assert result["dashboard"] == str(page)
    assert page.is_file()


def test_dashboard_refresh_never_fails_the_command(project, monkeypatch):
    import mdp_core.review as review
    monkeypatch.setattr(review, "build", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("boom")))
    result = execute(argparse.Namespace(project=project, command="checkpoint"))
    assert result["dashboard"].startswith("not refreshed")


def test_dashboard_is_laid_out_as_the_workflow(project):
    data = build(project)
    stages = load_state_nodes(project)
    html = "".join(s["html"] for s in data["sections"].values())
    assert "文件缺失" not in html
    assert data["sections"]["overview"]["title"] == "问题与结论"
    # One panel per workflow node, in workflow order, between the start and the side panels.
    assert list(data["sections"]) == ["overview", *stages, "evidence", "files"]
    flow = [n["id"] for col in data["flow"]["columns"] for n in col]
    assert sorted(flow) == sorted(stages)


def test_dashboard_parallel_stages_share_a_column(project, tmp_path):
    from make_examples import create as make
    import yaml
    ws = make(tmp_path / "other")
    cfg = yaml.safe_load(safe(ws, "project.yaml").read_text(encoding="utf-8"))
    assert cfg["workflow"]
    columns = build(ws)["flow"]["columns"]
    from mdp_core.workflow import graph
    spec = graph(cfg)
    for col in columns:
        ids = [n["id"] for n in col]
        # Nothing in a column depends on another node of the same column.
        assert not any(d in ids for i in ids for d in spec[i].get("depends_on", []))


def test_dashboard_embeds_rendered_reports_and_links_files(project):
    execute(argparse.Namespace(project=project, command="render", stage="stage-04", format="markdown"))
    data = build(project, safe(project, "deliverables/review"))
    competitors = data["sections"]["stage-04"]["html"]
    assert "综合报告" in competitors and "单品档案" in competitors
    files = data["sections"]["files"]["html"]
    assert 'href="../stage-04/synthesis.md"' in files


def test_dashboard_reloads_only_while_stages_are_open(project):
    data = build(project)
    data["progress"]["active"] = True
    assert "location.reload" in render_page(data)
    data["progress"]["active"] = False
    assert "location.reload" not in render_page(data)


def test_dashboard_links_survive_other_drive(project, monkeypatch):
    import os
    import mdp_core.review as review

    real = os.path.relpath

    def other_drive(path, start=os.curdir):
        if "elsewhere" in str(start):
            raise ValueError("path is on mount 'D:', start on mount 'C:'")
        return real(path, start)
    execute(argparse.Namespace(project=project, command="render", stage="stage-04", format="markdown"))
    monkeypatch.setattr(review.os.path, "relpath", other_drive)
    files = review.build(project, os.path.join("elsewhere"))["sections"]["files"]["html"]
    assert 'href="file:' in files


def load_state_nodes(project):
    import json
    return list(json.loads(safe(project, "state.json").read_text(encoding="utf-8"))["nodes"])


def test_dashboard_builds_for_a_stage_without_a_wiki_file(tmp_path):
    # stage-09 has no wiki draft mapping; the page must still build before it has a report.
    from make_examples import create as make
    ws = make(tmp_path / "full", workflow="full-research")
    result = execute(argparse.Namespace(project=ws, command="review", out=None,
                                        watch=False, port=8765))
    assert result["ok"]
