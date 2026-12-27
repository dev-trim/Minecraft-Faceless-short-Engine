import base64
from pathlib import Path
from llm.schema import Scene
from llm.prompts import SCENE_PROMPT

from llm.llm import get_llm

def understand(frames:list[str],words:list,peaks:list[float],fps:int=4)->Scene:
    content=[
        {'type':'text',
         'text':f'{SCENE_PROMPT}\nTranscript: {words}\nSound peaks: {peaks}'}
    ]

    for i,path in enumerate(frames):
        data = base64.b64encode(Path(path).read_bytes()).decode()
        content.append({"type": "text", "text": f"t={i / fps:.2f}s"})
        content.append({"type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{data}"}})

    llm = get_llm().with_structured_output(Scene)
    return llm.invoke([{"role": "user", "content": content}])