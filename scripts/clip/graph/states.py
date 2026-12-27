from typing import TypedDict

class Word(TypedDict):
    start:float
    end:float
    text:str

class State(TypedDict, total=False):
    clip:str           # input video path
    slug:str           # project name
    audio:str          # extracted WAV
    words:list[Word]
    peaks:list[float]  # times of loud sounds
    frames:list[str]   # frame image paths
    setting: str
    camera_cuts: list[float]
    actors: list[dict]
    events: list[dict]
    errors:list[str]   # validation errors to fix on retry
    attempts:int
    video:str          # final render