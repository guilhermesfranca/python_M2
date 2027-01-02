from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    """Represent a space station and validate its operational data."""
    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=1, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0.0, le=100.0)
    oxygen_level: float = Field(..., ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(default=None, max_length=200)


def print_sep() -> None:
    """Print a visual separator."""
    print("=" * 40)


def show_station(station: SpaceStation) -> None:
    """Display the station's main operational information."""
    print("Valid station created:")
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    status = "Operational" if station.is_operational else "Not operational"
    print(f"Status: {status}")
    print()
    print_sep()


def main() -> None:
    """Create and validate examples."""
    print("Space Station Data Validation")
    print_sep()
    try:
        station = SpaceStation.model_validate({
            "station_id": "ISS001",
            "name": "International Space Station",
            "crew_size": 6,
            "power_level": 85.5,
            "oxygen_level": 92.3,
            "last_maintenance": "2026-12-15T10:30:00",
            })
        show_station(station)
    except ValidationError as e:
        print("Unexpected validation error:")
        print(e.errors()[0]["msg"])
    try:
        SpaceStation.model_validate({
            "station_id": "ISS002",
            "name": "Broken Station",
            "crew_size": 25,
            "power_level": 50.0,
            "oxygen_level": 50.0,
            "last_maintenance": "2026-12-15T10:30:00",
        })
    except ValidationError as e:
        print("Expected validation error:")
        print(e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
