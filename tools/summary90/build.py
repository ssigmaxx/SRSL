import base64, io, pathlib
from PIL import Image

root = pathlib.Path(__file__).resolve().parents[2]
tpl = (root / "tools/summary90/template.html").read_text(encoding="utf-8")


def data_uri(name):
    im = Image.open(root / "spectrogram_images" / name).convert("RGB")
    if im.width > 1100:
        im = im.resize((1100, int(im.height * 1100 / im.width)))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=82)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


out = (tpl.replace("{{IMG1}}", data_uri("1_types.png"))
          .replace("{{IMG2}}", data_uri("2_narrow_vs_wide.png"))
          .replace("{{IMG3}}", data_uri("3_annotated.png")))
dest = root / "EXAM_90MIN_SUMMARY.html"
dest.write_text(out, encoding="utf-8")
print(dest, len(out) // 1024, "KB")
