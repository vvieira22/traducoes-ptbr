# Como contribuir

## Adicionar uma tradução

1. Crie `games/<slug>/` com `manifest.json`, `README.md` e
   `GUIA_STEAM.txt`, seguindo
   [`games/prototype-ptbr/manifest.json`](games/prototype-ptbr/manifest.json).
2. Adicione a entrada em [`catalog.json`](catalog.json).
3. Coloque capturas em `games/<slug>/screenshots/`.
4. Publique um **GitHub Release** com:
   - instalador (`.exe` ou `.zip`);
   - código-fonte;
   - `SHA256SUMS.txt`.
   Para arquivos que substituem dados do jogo, o release deve conter apenas
   os **patches/deltas** (ex.: `zstd --patch-from` ou `bsdiff4`), não o
   arquivo inteiro.
5. Rode `python tools/validate_catalog.py`.
6. Abra um Pull Request.

## Requisitos

- A tradução deve ser sua ou ter autorização/créditos do autor original.
- **Nenhum arquivo do jogo** pode ser incluído (assets, executáveis,
  arquivos de dados originais, cracks).
- Quando o arquivo traduzido substituir um arquivo do jogo, publique apenas o
  **delta/patch** contra o original limpo (`zstd --patch-from`, `bsdiff4`,
  etc.). Não suba o arquivo inteiro.
- Não inclua assets não traduzidos (texturas, áudio, vídeos, executáveis) só
  para fazer o mod funcionar.
- O instalador deve ser verificável: HTTPS + SHA-256 + fonte.
- Deve haver um jeito de **desinstalar/restaurar** o original.
- Créditos claros no manifesto e no instalador.
- Licença compatível com a distribuição do instalador/código.
- Pedidos de remoção de autores/publishers são atendidos; veja
  [`TAKEDOWN.md`](TAKEDOWN.md).

## Validação

```powershell
python tools/validate_catalog.py
```

Rode essa validação localmente antes de abrir um Pull Request.

## Estilo

- IDs em minúsculas, com hífen (`prototype-ptbr`).
- Versões curtas de dois números (`1.0` para reempacotamento fiel; `1.1+` quando houver evolução técnica/deltas ou adaptação de build — nunca `1.0.1`).
- Descrições curtas, sem spoilers.
