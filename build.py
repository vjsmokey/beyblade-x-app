# Ricostruisce index.html inserendo le immagini (src/assets.json) nel template.
import pathlib
src = pathlib.Path(__file__).parent / "src"
html = (src / "template.html").read_text().replace("__ASSETS__", (src / "assets.json").read_text()).replace("__STATS__", (src / "stats.json").read_text())
(pathlib.Path(__file__).parent / "index.html").write_text(html)
print("index.html aggiornato")
