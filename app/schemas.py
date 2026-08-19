from typing import Optional, List
from pydantic import BaseModel


class Location(BaseModel):
    name: Optional[str] = None
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class Depth(BaseModel):
    min: Optional[float] = None
    max: Optional[float] = None
    unit: str = "m"


class TimeRange(BaseModel):
    start: Optional[str] = None
    end: Optional[str] = None


class QueryRequest(BaseModel):
    query: str


class QueryResponse(BaseModel):
    intent: Optional[str] = None
    parameter: Optional[str] = None
    location: Optional[Location] = None
    depth: Optional[Depth] = None
    depths: Optional[List[float]] = None
    aggregation: Optional[str] = None
    time: Optional[TimeRange] = None