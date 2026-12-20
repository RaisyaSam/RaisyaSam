from pathlib import Path
import duckdb

here = Path(__file__).resolve().parent
case = (here / "case.sql").read_text()
repair = (here / "recover.sql").read_text()
query = case.split("VIEW exceptions AS\n")[1].split(";")[0]
assert query in (here.parent / "README.md").read_text()
with duckdb.connect() as db:

    def controls():
        assert db.sql("FROM controls").fetchone() == (
            10000,
            10000,
            125000000,
            125000000,
            0,
        )

    assert db.execute(case).fetchone() == (25000,)
    controls()
    rows = db.sql("FROM exceptions ORDER BY id").fetchall()
    assert rows == [("P041", 0, -12500), ("P042", 2, 12500)]
    print("Before correction", rows)
    for replay in range(2):
        db.execute(repair)
        controls()
        assert db.sql("FROM exceptions").fetchall() == []
        assert db.sql("SELECT count(DISTINCT payout) FROM settlements").fetchone() == (
            10000,
        )
        assert db.sql(
            "SELECT count(*) FROM settlements WHERE payout <> 'S'||id"
        ).fetchone() == (0,)
        print("Correction", replay + 1, "— 10,000 unique payouts, zero exceptions")
    db.execute("INSERT INTO settlements VALUES ('outside','unknown',100)")
    assert db.sql("FROM exceptions").fetchone() == ("unknown", 1, 100)
