from logistics_rsd.cli import main
from logistics_rsd.rsd import HEADER, bundled, read, validate


def test_bundled_file_is_valid_and_complete() -> None:
    header, rows = read(bundled())
    assert validate(header, rows) == []
    assert len(rows) == 10
    assert {r["O*NET Job Codes"] for r in rows} == {"43-5011.01", "13-1041.08"}


def test_validator_catches_problems() -> None:
    row = {h: "" for h in HEADER}
    row.update(
        {
            "RSD Name": "X",
            "Skill Statement": "No period",
            "Detailed Occupations": "43-5011",
            "O*NET Job Codes": "13-1041.08",
        }
    )
    problems = validate(HEADER, [row, dict(row)])
    assert any("period" in p for p in problems)
    assert any("duplicate" in p for p in problems)
    assert any("does not sit" in p for p in problems)
    assert validate(["wrong"], []) == ["header does not match OSMT's batch-import columns"]


def test_demo(capsys) -> None:  # type: ignore[no-untyped-def]
    assert main(["demo"]) == 0
    assert "10 skills, 0 problems" in capsys.readouterr().out
