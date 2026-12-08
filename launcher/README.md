# Launcher (protótipo)

Requisitos: Python 3.10+ (Tkinter incluso no Windows).

```powershell
python launcher/catalog_launcher.py
```

O launcher tenta ler o catálogo do GitHub; se não conseguir, usa o
`catalog.json` local do repositório.

Ele detecta os jogos Steam instalados, mostra quais têm tradução e permite
baixar o instalador com conferência de SHA-256.

> Protótipo: revise e assine antes de distribuir em escala. Veja
> `docs/LAUNCHER.md` e `SECURITY.md`.
