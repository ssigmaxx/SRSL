import pathlib
d = pathlib.Path(__file__).parent
t = (d / "template.html").read_text(encoding="utf-8")
data = (d / "data1.js").read_text(encoding="utf-8") + "\n" + (d / "data2.js").read_text(encoding="utf-8")
assert "</script" not in data.lower()
out = t.replace("/*DATA*/", data)
dest = d.parent.parent / "EXERCISE_REFLECTION_TEACHER.html"
dest.write_text(out, encoding="utf-8")
print(dest, len(out))
