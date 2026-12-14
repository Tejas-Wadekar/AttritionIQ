"""Builds web/index.html (single self-contained file) from index.template.html + demo_data.json.
Refresh demo data with:  python frontend/make_demo_data.py   (needs trained models)"""
import pathlib
here = pathlib.Path(__file__).parent
tpl = (here / "index.template.html").read_text(encoding="utf8")
demo = (here / "demo_data.json").read_text(encoding="utf8").replace("</", "<\\/")
out = here.parent / "web" / "index.html"; out.parent.mkdir(exist_ok=True)
out.write_text(tpl.replace("__DEMO_DATA__", demo), encoding="utf8"); print("built", out, out.stat().st_size // 1024, "KB")
