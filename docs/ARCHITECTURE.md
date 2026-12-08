# Arquitetura do hub de traduÃ§Ãµes

## Objetivo

Um catÃ¡logo aberto de traduÃ§Ãµes PT-BR com:

- descoberta fÃ¡cil (site/launcher, busca por nome/AppID);
- instaladores oficiais, com SHA-256 e cÃ³digo-fonte;
- desinstalaÃ§Ã£o que restaura o jogo;
- crÃ©ditos e licenÃ§a de cada traduÃ§Ã£o;
- nenhum arquivo de jogo distribuÃ­do.

## Estrutura do repositÃ³rio

```
catalog.json                 # Ã­ndice de todos os jogos
schema/catalog.schema.json   # contrato do catÃ¡logo
games/<slug>/manifest.json   # detalhes da traduÃ§Ã£o
games/<slug>/screenshots/    # capturas
index.html                   # site estÃ¡tico com busca
launcher/                    # protÃ³tipo de launcher
tools/validate_catalog.py    # validaÃ§Ã£o usada no CI
```

## CatÃ¡logo

`catalog.json` Ã© a fonte de verdade. Cada entrada tem:

- `id`, `name`, `steam_appid`, `build`, `language`, `version`, `status`;
- `installer` (URL, SHA-256, tamanho, tipo);
- `package` (opcional, ZIP com leia-me e capturas);
- `source` (cÃ³digo-fonte e dados);
- `manifest` (caminho do manifesto detalhado);
- `screenshots`, `credits`, `tags`.

O CI valida o JSON, os hashes, os links HTTPS e a existÃªncia dos arquivos
locais. O release de cada jogo Ã© um **GitHub Release** com assets.

## Site

`index.html` lÃª `catalog.json` no navegador e permite buscar por nome,
AppID ou tag. Pode ser publicado no GitHub Pages (branch `main`, raiz).
Como Ã© estÃ¡tico, nÃ£o precisa de servidor.

## Launcher (protÃ³tipo)

`launcher/catalog_launcher.py`:

1. LÃª o catÃ¡logo (raw do GitHub ou `catalog.json` local).
2. Detecta jogos Steam instalados lendo `libraryfolders.vdf` e
   `appmanifest_*.acf`.
3. Mostra quais tÃªm traduÃ§Ã£o disponÃ­vel.
4. Baixa o instalador do release, confere o SHA-256 e abre o Setup.

O launcher nunca executa scripts arbitrÃ¡rios: sÃ³ o instalador declarado no
catÃ¡logo, apÃ³s conferir o hash e com confirmaÃ§Ã£o do usuÃ¡rio.

## Adicionar um jogo

1. Crie `games/<slug>/manifest.json` (veja o Prototype como modelo).
2. Adicione a entrada em `catalog.json`.
3. Crie um release com:
   - instalador assinado ou com hash;
   - pacote `.zip`;
   - cÃ³digo-fonte;
   - `SHA256SUMS.txt`.
4. Inclua capturas em `games/<slug>/screenshots/`.
5. Rode `python tools/validate_catalog.py`.
6. Abra um Pull Request.

## Escalabilidade

- O catÃ¡logo Ã© um Ãºnico JSON; o site e o launcher o consomem.
- Para muitos jogos, cada traduÃ§Ã£o pode ter seu prÃ³prio repositÃ³rio e o
  catÃ¡logo sÃ³ aponta para o release (URL + hash).
- O launcher pode filtrar automaticamente pelos AppIDs instalados, o que
  resolve â€œqual traduÃ§Ã£o serve no meu PC?â€.
- Futuro: catÃ¡logo assinado, atualizaÃ§Ãµes delta (como no Prototype) e
  instalaÃ§Ã£o silenciosa com progresso.

## SeguranÃ§a

- HTTPS obrigatÃ³rio.
- SHA-256 publicado no catÃ¡logo, no release e no `SHA256SUMS.txt`.
- CÃ³digo-fonte e build reproduzÃ­vel.
- Assinatura de cÃ³digo recomendada (SignPath Foundation para open source,
  OV/EV para projetos comerciais).
- Nenhum arquivo de jogo, crack ou conteÃºdo pirata.

