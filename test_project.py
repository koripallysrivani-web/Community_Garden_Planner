import tempfile
from pathlib import Path
from garden_planner.models import GardenRecord
from garden_planner.storage import Storage, validate_record
from garden_planner.logic import summary, filter_records

def test_validation_and_summary():
    r=GardenRecord("1","Bed A","Tomato","2026-01-01","2026-02-01","Harvested","Good",2.5)
    validate_record(r)
    assert summary([r])["harvest_total_kg"] == 2.5
    assert len(filter_records([r], "toma")) == 1

def test_storage_roundtrip():
    with tempfile.TemporaryDirectory() as d:
        s=Storage(d)
        r=GardenRecord("1","Bed A","Tomato","2026-01-01")
        s.save([r])
        assert s.load()[0].plant == "Tomato"
