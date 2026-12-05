from config.config import SECTIONS, load_config


def test_shipped_yaml_has_every_section():
    config = load_config("config/config.yaml")
    assert all(config[s] for s in SECTIONS)
    assert config["llm"]["model"] == "llama3.1:8b"


def test_missing_file_and_empty_sections_fall_back(tmp_path):
    assert all(load_config(str(tmp_path / "nope.yaml"))[s] == {} for s in SECTIONS)
    partial = tmp_path / "partial.yaml"
    partial.write_text("llm:\n  model: qwen\nvoice:\n")
    config = load_config(str(partial))
    assert config["llm"] == {"model": "qwen"} and config["voice"] == {} and config["memory"] == {}


def test_non_mapping_is_refused(tmp_path):
    bad = tmp_path / "bad.yaml"
    bad.write_text("- just\n- a list\n")
    try:
        load_config(str(bad))
    except ValueError:
        return
    raise AssertionError("a list must be refused")
