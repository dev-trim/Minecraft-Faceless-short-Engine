from typing import Literal

from pydantic import BaseModel,Field

EventType=Literal[
    "move", "jump", "crouch", "look", "talk", "gesture",   # solo
    "attack", "shoot", "give", "follow",                   # between actors
    "hurt", "fall", "die", "respawn",                      # outcomes
    "place_block", "break_block", "use_item", "open",      # world
    "other",
]

class Actor(BaseModel):
    id: str = Field(description="a1, a2... stable for the whole clip")
    kind: str = Field(description="player, zombie, cow...")
    name: str | None = Field(description="name tag, if readable")
    look: str = Field(description="skin colours and held items")
    position: str = Field(description="where it starts, relative to landmarks")


class Event(BaseModel):
    start: float
    end: float
    type: EventType
    actor: str
    target: str | None = Field(description="actor id, block or item")
    detail: str = Field(description="short description, needed for 'other'")
    confidence: float = Field(ge=0, le=1)


class Scene(BaseModel):
    setting: str = Field(description="terrain, layout, landmarks, time of day")
    camera_cuts: list[float]
    actors: list[Actor]
    events: list[Event]