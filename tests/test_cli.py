from pathlib import Path

import pytest

from prismaflow.cli import _infer_format, main


@pytest.mark.parametrize(
    ("output", "expected"),
    [
        (None, "svg"),
        ("diagram.svg", "svg"),
        ("diagram.html", "html"),
        ("diagram.mmd", "mermaid"),
        ("diagram.yml", "yaml"),
        ("diagram.yaml", "yaml"),
        ("diagram.png", "png"),
        ("diagram.json", "json"),
        ("diagram.PNG", "png"),
        ("diagram.unknown", "svg"),
    ],
)
def test_infer_format(output: str | None, expected: str) -> None:
    assert _infer_format(output) == expected


def test_cli_validate_passes(capsys) -> None:  # type: ignore[no-untyped-def]
    exit_code = main(["validate", "examples/basic_new_review.json"])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert "Validation passed" in captured.out


def test_cli_render_svg(tmp_path: Path) -> None:
    output = tmp_path / "prisma.svg"
    exit_code = main(["render", "examples/basic_new_review.json", "-o", str(output)])
    assert exit_code == 0
    assert output.read_text(encoding="utf-8").startswith("<?xml")


def test_cli_render_png(tmp_path: Path) -> None:
    output = tmp_path / "prisma.png"
    exit_code = main(
        [
            "render",
            "examples/basic_new_review.json",
            "--format",
            "png",
            "--output",
            str(output),
        ]
    )
    assert exit_code == 0
    assert output.read_bytes().startswith(b"\x89PNG\r\n\x1a\n")