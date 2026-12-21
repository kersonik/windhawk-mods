"""Exercise the actual mod logic and compile Windows objects without loading hooks."""
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
cases = {
    "triple-caps": ("struct Sequence", "static void emitKey"),
    "vdd-focus": ("struct AppEntry", "// UIA calls"),
}

with tempfile.TemporaryDirectory() as tmp:
    for name, (start, end) in cases.items():
        mod = root / "mods" / (name + ".wh.cpp")
        code = mod.read_text(encoding="utf-8")
        assert code.startswith("// ==WindhawkMod==") and "// ==/WindhawkMod==" in code
        logic = code[code.index(start):code.index(end)]
        template = (root / "tests" / (name + ".in")).read_text(encoding="utf-8")
        if name == "vdd-focus":
            cache_start = code.index("struct Button {")
            cache_end = code.index("static SRWLOCK cacheLock", cache_start)
            template = template.replace("// INSERT CACHE LOGIC", code[cache_start:cache_end])
            start_click = code.index("struct ClickTarget")
            end_click = code.index("static TripleClickSequence tripleClick;")
            template = template.replace("// INSERT TRIPLE CLICK LOGIC", code[start_click:end_click])
        test = Path(tmp) / (name + ".cpp")
        test.write_text(template.replace("// INSERT LOGIC", logic), encoding="utf-8")
        exe = Path(tmp) / name
        subprocess.run(["g++", "-std=c++17", test, "-o", exe], check=True)
        subprocess.run([exe], check=True)
        subprocess.run([sys.executable, "-m", "ziglang", "c++", "-target",
                        "x86_64-windows-gnu", "-I", root / "tests/include",
                        "-c", mod, "-o", exe.with_suffix(".obj")], check=True)
        print(name, "passed")
