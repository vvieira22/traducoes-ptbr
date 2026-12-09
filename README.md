# Traduções PT-BR — Catálogo

Hub de traduções em português do Brasil para jogos, com **instaladores
verificáveis**, código-fonte e hashes SHA-256. O objetivo é facilitar a
descoberta e a instalação segura de traduções, sem distribuir arquivos dos
jogos.

> **Status:** repositório em preparação. Traduções disponíveis para **Prototype**
> (Steam, build 19788432), **Alan Wake** (Steam, AppID 108710),
> **Grand Theft Auto IV: The Complete Edition** (Steam, AppID 12210) e
> **Fahrenheit: Indigo Prophecy Remastered** (Steam, AppID 312840).

## Traduções disponíveis

| Jogo | Steam AppID | Build | Versão | Status |
|------|-------------|-------|--------|--------|
| [Prototype](games/prototype-ptbr/README.md) | 10150 | 19788432 | 1.1 | Disponível |
| [Alan Wake](games/alan-wake-ptbr/README.md) | 108710 | 14596864 | 1.0 | Disponível |
| [Grand Theft Auto IV: The Complete Edition](games/gta-iv-ptbr/README.md) | 12210 | 14009960 | 1.0 | Disponível |
| [Fahrenheit: Indigo Prophecy Remastered](games/fahrenheit-ptbr/README.md) | 312840 | 1134738 | 1.0 | Disponível |

## Como instalar uma tradução

1. Baixe o instalador da tradução na página do jogo ou no
   [release](https://github.com/vvieira22/traducoes-ptbr/releases).
2. Confira o SHA-256 com o `SHA256SUMS.txt` do release.
3. Execute o instalador como Administrador.
4. Selecione a pasta do jogo (o instalador detecta automaticamente).
5. O próprio Setup aplica a tradução.
6. Para desinstalar/restaurar, use o Painel de Controle.

## Como o catálogo funciona

- [`catalog.json`](catalog.json) — lista de jogos, builds, versões, links e hashes.
- [`schema/catalog.schema.json`](schema/catalog.schema.json) — formato do catálogo.
- [`index.html`](index.html) — site estático com busca por nome/AppID para
  GitHub Pages.
- [`launcher/`](launcher/) — protótipo de launcher que lê o catálogo, detecta
  jogos Steam instalados e prepara o download/instalação.
- [`games/<slug>/`](games/prototype-ptbr/) — README, guia da Steam,
  capturas e `manifest.json` de cada tradução.

## Como adicionar um jogo

1. Crie `games/<slug>/` com `manifest.json`, `README.md` e
   `GUIA_STEAM.txt`, seguindo o exemplo do Prototype.
2. Adicione uma entrada em `catalog.json`.
3. Publique o instalador e o código-fonte em um **GitHub Release** com hashes
   SHA-256.
4. Inclua créditos da tradução original e licença compatível.
5. Rode `python tools/validate_catalog.py` e abra um Pull Request.

Regras: **não** incluir arquivos do jogo, cracks, executáveis não
verificáveis ou conteúdo pirata. O catálogo só aponta para releases oficiais
com hash e fonte.

## Busca e launcher

- **Site:** a página `index.html` lê o `catalog.json` e permite buscar por
  nome ou AppID da Steam. Pode ser hospedada no GitHub Pages.
- **Launcher (protótipo):** lê o catálogo, encontra os jogos instalados nas
  bibliotecas da Steam e mostra quais têm tradução. O próximo passo é baixar
  o instalador, verificar o SHA-256 e executar o Setup apontando para a pasta
  do jogo.

Veja [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) e
[`docs/LAUNCHER.md`](docs/LAUNCHER.md).

## Segurança e confiança

- Downloads apenas por HTTPS, de releases oficiais.
- SHA-256 publicado no catálogo e no `SHA256SUMS.txt`.
- Código-fonte e build reproduzível para cada tradução.
- Recomendação de assinatura de código (SignPath Foundation para open source,
  ou certificado OV/EV).
- O launcher nunca executa scripts arbitrários; só baixa o instalador
  declarado no catálogo após conferir o hash.

Veja [`SECURITY.md`](SECURITY.md).

## Créditos e licença

- Código do catálogo/launcher: MIT (`LICENSE`).
- Traduções: créditos dos autores originais em cada manifesto.
- Nenhum arquivo de jogo é distribuído.
