"""Gera central-escritorio.html (versão completa, só para uso local) juntando
index.html com o arquivo local modelos-contratos.js, que não vai para o GitHub.
Uso: python3 montar.py"""
from pathlib import Path
base = Path(__file__).parent
html = (base / "index.html").read_text(encoding="utf-8")
tag = '<script src="modelos-contratos.js"></script>'
local = base / "modelos-contratos.js"
assert tag in html, "marcador não encontrado em index.html"
conteudo = local.read_text(encoding="utf-8") if local.exists() else ""
(base / "central-escritorio.html").write_text(html.replace(tag, "<script>\n" + conteudo + "\n</script>" if conteudo else ""), encoding="utf-8")
print("central-escritorio.html gerado" + ("" if conteudo else " (SEM os modelos locais)"))
