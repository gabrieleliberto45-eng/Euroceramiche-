import sys, subprocess
ns = {}; exec(open(sys.argv[1]).read(), {"D": "."}, ns)
txt = " ".join(l[1] for l in ns["LINES"])
subprocess.run([".venv/bin/piper", "-m", "work/piper/it_IT-paola-medium.onnx", "--length-scale", sys.argv[3], "--sentence-silence", "0.12", "-f", sys.argv[2]], input=txt.encode(), check=True, capture_output=True)
