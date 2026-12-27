from langgraph.graph import StateGraph,START,END

from graph.states import State
from graph.nodes import (
    audio_node,transcribe_node,frames_node,
    peaks_node,understand_node
)

def build_graph():
    g=StateGraph(State)
    g.add_node("extract_audio", audio_node)
    g.add_node("transcribe", transcribe_node)
    g.add_node("find_peaks", peaks_node)
    g.add_node("extract_frames", frames_node)
    g.add_node("understand", understand_node)

    g.add_edge(START, "extract_audio")
    g.add_edge(START, "extract_frames")
    g.add_edge("extract_audio", "transcribe")
    g.add_edge("extract_audio", "find_peaks")
    g.add_edge(["transcribe", "find_peaks", "extract_frames"], "understand")  # waits for all
    g.add_edge("understand", END)

    return g.compile()