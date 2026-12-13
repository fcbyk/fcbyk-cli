import os

import pytest

import importlib

pick_service_mod = importlib.import_module("fcbyk.commands.pick.service")
PickService = pick_service_mod.PickService


def test_list_files_returns_empty_on_none():
    s = PickService("cfg.json", {"items": []})
    assert s.list_files(None) == []


def test_list_files_single_file(tmp_path):
    f = tmp_path / "a.txt"
    f.write_text("hi", encoding="utf-8")

    s = PickService("cfg.json", {"items": []})
    out = s.list_files(str(f))
    assert out == [{"name": "a.txt", "path": str(f), "size": 2}]


def test_list_files_directory_sorted(tmp_path):
    (tmp_path / "b.txt").write_text("b", encoding="utf-8")
    (tmp_path / "a.txt").write_text("aa", encoding="utf-8")

    s = PickService("cfg.json", {"items": []})
    out = s.list_files(str(tmp_path))

    assert [x["name"] for x in out] == ["a.txt", "b.txt"]


def test_list_files_dir_not_found(tmp_path):
    s = PickService("cfg.json", {"items": []})
    out = s.list_files(str(tmp_path / "missing"))
    assert out == []


def test_generate_redeem_codes_properties():
    s = PickService("cfg.json", {"items": []})
    codes = list(s.generate_redeem_codes(10, length=4))
    assert len(codes) == 10
    assert len(set(codes)) == 10
    assert all(len(c) == 4 for c in codes)
    assert all(c.isalnum() and c.upper() == c for c in codes)


def test_pick_item_empty_items_prints_error(monkeypatch):
    s = PickService("cfg.json", {"items": []})

    lines = []
    monkeypatch.setattr("click.echo", lambda msg="", **k: lines.append(msg))

    s.pick_item([])
    assert any("No items available" in str(x) for x in lines)


def test_load_items_missing_file_does_not_write(tmp_path):
    """文件不存在时只返回默认值，不创建文件或目录"""
    target = tmp_path / "nested" / "data.json"
    s = PickService(str(target), {"items": []})

    assert s._load_items_data() == {"items": []}
    assert not target.exists()
    assert not target.parent.exists()


def test_clear_items_empty_does_not_write(monkeypatch, tmp_path):
    """清空空列表时不应写盘"""
    writes = []
    monkeypatch.setattr(
        pick_service_mod.storage, "save_json", lambda *a, **k: writes.append(a)
    )

    s = PickService(str(tmp_path / "data.json"), {"items": []})
    assert s.clear_items() == 0
    assert writes == []


def test_clear_redeem_codes_empty_does_not_write(monkeypatch, tmp_path):
    """清空空兑换码时不应写盘"""
    writes = []
    monkeypatch.setattr(
        pick_service_mod.storage, "save_json", lambda *a, **k: writes.append(a)
    )

    s = PickService(str(tmp_path / "data.json"), {"items": []})
    monkeypatch.setattr(s, "redeem_codes_file", str(tmp_path / "redeem_codes.json"))

    assert s.clear_redeem_codes_in_storage() == 0
    assert writes == []


def test_pick_item_runs_animation_without_sleep(monkeypatch):
    s = PickService("cfg.json", {"items": []})

    # 减少随机次数 + 禁用 sleep
    monkeypatch.setattr(pick_service_mod.random, "randint", lambda a, b: a)
    # animation 逻辑已迁移到 output，这里 mock output 中的相关依赖
    monkeypatch.setattr("fcbyk.cli_support.output.time.sleep", lambda *_: None)
    monkeypatch.setattr("fcbyk.cli_support.output.random.choice", lambda items: items[0])

    lines = []
    monkeypatch.setattr("click.echo", lambda msg="", **k: lines.append(msg))

    s.pick_item(["x", "yy"])
    assert any("Random Pick" in str(x) for x in lines)
    assert any("Pick finished" in str(x) for x in lines)
