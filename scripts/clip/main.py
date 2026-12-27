import argparse
import json
import os
from pathlib import Path

from graph.workflow import build_graph

parser = argparse.ArgumentParser()
parser.add_argument("clip")
parser.add_argument("slug")
parser.add_argument("--provider", required=True, choices=["openai", "groq", "gemini"])
parser.add_argument("--model", required=True, help="a model that accepts images")
args = parser.parse_args()

os.environ["LLM_PROVIDER"] = args.provider
os.environ["LLM_MODEL"] = args.model

result = build_graph().invoke({"clip": args.clip, "slug": args.slug})

scene = {k: result[k] for k in ("setting", "camera_cuts", "actors", "events")}
out = Path("projects") / args.slug / "scene.json"
out.write_text(json.dumps(scene, indent=2), encoding="utf-8")
print(out)