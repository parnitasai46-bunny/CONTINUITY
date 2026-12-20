from datetime import datetime

from core.database import (
    initialize_database,
    add_record,
    get_all_records
)
from core.models import OperationalRecord


def test_database():
    initialize_database()

    record = OperationalRecord(
        record_id="INC001",
        record_type="incident",
        description="Repeated equipment interruption reported.",
        source="Facility report",
        timestamp=datetime.now(),
        status="Open"
    )

    add_record(record)

    records = get_all_records()

    assert any(row[0] == "INC001" for row in records)

    print("Database test passed!")


if __name__ == "__main__":
    test_database()