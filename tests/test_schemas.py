import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_all_schema_files_are_json_objects():
    for path in sorted((ROOT / "schemas").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["$schema"].endswith("2020-12/schema")
        assert data["type"] == "object"
        assert data["required"]


def test_rar_adapter_points_to_public_reference():
    adapter = json.loads(
        (ROOT / "examples" / "rar-adapter.json").read_text(encoding="utf-8")
    )
    assert adapter["repository"] == "kody-w/RAR"
    assert adapter["canonical_branch"] == "main"
    assert adapter["byte_algorithm"] == "sha256-lf-v1"


def test_spec_defines_full_crud_and_receipts():
    spec = (ROOT / "SPEC.md").read_text(encoding="utf-8").lower()
    for operation in ("create", "read", "update", "delete", "restore"):
        assert operation in spec
    assert "receipt" in spec
    assert "numeric github" in spec

