#!/usr/bin/env python3
import json, subprocess, struct
from pathlib import Path
app=Path("apps/live_adjustments")
s=json.loads((app/"app.json").read_text())
assert s["id"]=="live_adjustments" and s["title"]=="M_Engine"
assert s["screens"][0]["title"]==s["texts"]["zh-CN"]["title"]=="M_Engine"
assert subprocess.check_output(["git","hash-object",str(app/"icon.png")],text=True).strip()=="cfd808214842dfc7ca24301ca5284d6f8e00256b"
b=(app/"icon.png").read_bytes()
assert b.startswith(bytes.fromhex("89504e470d0a1a0a")) and struct.unpack(">II",b[16:24])==(140,140)
