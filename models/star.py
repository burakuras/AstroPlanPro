from dataclasses import dataclass, asdict
from typing import Dict, Any

@dataclass
class Star:
    name: str
    ra: float
    dec: float
    epoch: float
    period: float

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Star":
        return cls(
            name=str(data["name"]),
            ra=float(data["ra"]),
            dec=float(data["dec"]),
            epoch=float(data["epoch"]),
            period=float(data["period"])
        )

    to_dict = asdict