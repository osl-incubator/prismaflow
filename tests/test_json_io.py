from pathlib import Path

from prismaflow import PrismaFlow
from prismaflow.io.json import dump_json, load_json


def test_load_json_from_string() -> None:
    flow = PrismaFlow.from_json("examples/basic_new_review.json")
    json_data = flow.to_json()

    loaded_flow = load_json(json_data)

    assert loaded_flow == flow


def test_load_json_from_file(tmp_path: Path) -> None:
    flow = PrismaFlow.from_json("examples/basic_new_review.json")
    json_path = tmp_path / "flow.json"
    json_path.write_text(flow.to_json(), encoding="utf-8")

    loaded_flow = load_json(json_path)

    assert loaded_flow == flow


def test_dump_json_returns_json_string() -> None:
    flow = PrismaFlow.from_json("examples/basic_new_review.json")

    json_data = dump_json(flow)

    assert json_data.startswith("{\n")
    assert PrismaFlow.model_validate_json(json_data) == flow


def test_dump_json_writes_file(tmp_path: Path) -> None:
    flow = PrismaFlow.from_json("examples/basic_new_review.json")
    output_path = tmp_path / "flow.json"

    json_data = dump_json(flow, output_path)

    assert output_path.read_text(encoding="utf-8") == json_data + "\n"
    assert PrismaFlow.model_validate_json(json_data) == flow