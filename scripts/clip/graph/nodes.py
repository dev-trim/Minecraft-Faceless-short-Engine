from media.extract_audio import extract_audio
from media.transcribe import transcribe
from media.frames import extract_frames
from media.peaks import find_peaks
from llm.understand import understand
from graph.states import State

def audio_node(state:State) ->dict:
    "Extracts the audio from the clip"
    out=extract_audio(state['clip'],state['slug'])
    return {'audio':str(out)}

def transcribe_node(state:State)->dict:
    return {'words':transcribe(state['audio'])}

def frames_node(state:State)->dict:
    return {'frames':extract_frames(state['clip'],state['slug'])}

def peaks_node(state:State) ->dict:
    return {'peaks':find_peaks(state['audio'])}

def understand_node(state: State) -> dict:
    scene = understand(state["frames"], state["words"], state["peaks"])
    return scene.model_dump()