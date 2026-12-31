"""Run every ```python block of the books and compare what it prints with the ```out block below it.

    ~/.local/bin/uv run --with numpy python books/check_books.py [robotics|python] [NN ...] [--fix]

--fix writes the real output into the book (then read the text around it again).

All blocks of one chapter share one namespace, like cells of a notebook. ```py blocks are only checked for syntax.
"""
import ast
import concurrent.futures as cf
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import textwrap

HERE = pathlib.Path(__file__).resolve().parent
FIX = "--fix" in sys.argv
RUNNER = r'''
import contextlib, io, json, sys, traceback
blocks = json.load(open(sys.argv[1])); ns = {"__name__": "__main__"}; res = []
for lang, src in blocks:
    buf = io.StringIO(); err = ""
    try:
        with contextlib.redirect_stdout(buf):
            exec(compile(src, "<book>", "exec"), ns)
    except BaseException:
        err = traceback.format_exc(limit=-2)
    res.append([buf.getvalue(), err])
json.dump(res, open(sys.argv[2], "w"))
'''


def check(path: pathlib.Path) -> tuple[str, int, list[str]]:
    import json
    text = path.read_text(encoding="utf-8")
    found = re.findall(r"^```([^\n]*)\n(.*?)^```\s*$", text, flags=re.S | re.M)
    bad, blocks, want = [], [], []
    for i, (lang, src) in enumerate(found):
        if lang == "python":
            blocks.append((lang, src))
            nxt = found[i + 1] if i + 1 < len(found) else ("", "")
            want.append(nxt[1] if nxt[0] == "out" else None)
        elif lang == "py":
            try:
                ast.parse(textwrap.dedent(src))
            except SyntaxError as e:
                bad.append(f"py block does not parse: {e}: {src[:80]!r}")
    if blocks:
        with tempfile.TemporaryDirectory() as tmp:
            a, b, r = (pathlib.Path(tmp) / n for n in ("in.json", "res.json", "runner.py"))
            a.write_text(json.dumps(blocks)); r.write_text(RUNNER)
            env = {**os.environ, "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "PYTHONHASHSEED": "0"}
            env.pop("PYTHONPATH", None)
            try:
                p = subprocess.run([sys.executable, str(r), str(a), str(b)], cwd=tmp, env=env, capture_output=True, text=True, timeout=180, stdin=subprocess.DEVNULL)
            except subprocess.TimeoutExpired:
                return path.name, len(blocks), ["too slow (180 s)"]
            if not b.exists():
                return path.name, len(blocks), ["crashed: " + p.stderr[-400:]]
            tidy = lambda s: "\n".join(x.rstrip() for x in s.strip("\n").rstrip().splitlines())
            for (_, src), exp, (got, err) in zip(blocks, want, json.loads(b.read_text())):
                if FIX and not err and exp is not None and tidy(exp) != tidy(got):
                    old, new = f"```python\n{src}```\n```out\n{exp}```", f"```python\n{src}```\n```out\n{tidy(got)}\n```"
                    if text.count(old) == 1:
                        text = text.replace(old, new)
                        path.write_text(text, encoding="utf-8")
                        print(f"--- {path.name}: {src.strip().splitlines()[0][:60]}\n{tidy(got)}")
                        continue
                if err:
                    bad.append(f"ERROR in {src[:70]!r}\n{err[-500:]}")
                elif exp is None and got.strip():
                    bad.append(f"prints, but the book shows no output: {src[:60]!r}\n--- got\n{tidy(got)}")
                elif exp is not None and tidy(exp) != tidy(got):
                    bad.append(f"other output than printed in the book: {src[:60]!r}\n--- got\n{tidy(got)}\n--- book\n{tidy(exp)}")
    return path.name, len(blocks), bad


if __name__ == "__main__":
    names = [a for a in sys.argv[1:] if not a.isdigit() and not a.startswith("-")] or ["robotics", "python"]
    nums = {int(a) for a in sys.argv[1:] if a.isdigit()}
    files = [f for n in names for f in sorted((HERE / n).glob("[0-9]*.md")) if not nums or int(f.name[:2]) in nums]
    total = wrong = 0
    with cf.ThreadPoolExecutor(6) as ex:
        for name, n, bad in ex.map(check, files):
            total += n; wrong += len(bad)
            if bad:
                print(f"\n=== {name}")
                print("\n".join(bad))
    print(f"\n{len(files)} chapters, {total} programs run, {wrong} problems")
    sys.exit(bool(wrong))
