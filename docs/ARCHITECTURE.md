# Arquitetura do hub de traduções

## Objetivo

Um catálogo aberto de traduções PT-BR com:

- descoberta fácil (site/launcher, busca por nome/AppID);
- instaladores oficiais, com SHA-256 e código-fonte;
- desinstalação que restaura o jogo;
- créditos e licença de cada tradução;
- nenhum arquivo de jogo distribuído.

## Estrutura do repositório

```
catalog.json                  # índice de todos os jogos
schema/catalog.schema.json    # contrato do catálogo
index.html                    # site estático com busca
launcher/                     # protótipo de launcher
tools/validate_catalog.py     # validação local do catálogo
docs/                         # documentação do hub
games/<slug>/manifest.json    # contrato da tradução
games/<slug>/README.md        # página do jogo
games/<slug>/GUIA_STEAM.txt   # guia pronto para publicar na Steam
games/<slug>/screenshots/     # capturas
```

Regra de organização: nada específico de um jogo fica em `docs/` ou na raiz.
Tudo do jogo — README, manifesto, notas, guia e capturas — fica em
`games/<slug>/`.

## Padrão de instalação

Toda tradução segue o mesmo contrato: instalador com desinstalador que
restaura o original, SHA-256, código-fonte publicado, `manifest.json` e
guia. O comportamento interno pode variar (Inno Setup, patcher etc.), mas a
experiência e os campos do catálogo são iguais.

## Catálogo

`catalog.json` é a fonte de verdade. Cada entrada tem:

- `id`, `name`, `steam_appid`, `build`, `language`, `version`, `status`;
- `installer` (URL, SHA-256, tamanho, tipo);
- `package` (opcional, ZIP com leia-me e capturas);
- `source` (código-fonte e dados);
- `manifest` (caminho do manifesto detalhado);
- `screenshots`, `credits`, `tags`.

A validação local confere o JSON, os hashes, os links HTTPS e a existência
dos arquivos locais. O release de cada jogo é um **GitHub Release** com
assets.

## Site

`index.html` lê `catalog.json` no navegador e permite buscar por nome,
AppID ou tag. Pode ser publicado no GitHub Pages (branch `main`, raiz).
Como é estático, não precisa de servidor.

## Launcher (protótipo)

`launcher/catalog_launcher.py`:

1. Lê o catálogo (raw do GitHub ou `catalog.json` local).
2. Detecta jogos Steam instalados lendo `libraryfolders.vdf` e
   `appmanifest_*.acf`.
3. Mostra quais têm tradução disponível.
4. Baixa o instalador do release, confere o SHA-256 e abre o Setup.

O launcher nunca executa scripts arbitrários: só o instalador declarado no
catálogo, após conferir o hash e com confirmação do usuário.

## Adicionar um jogo

1. Crie `games/<slug>/` com `manifest.json`, `README.md` e
   `GUIA_STEAM.txt` (veja o Prototype como modelo).
2. Adicione a entrada em `catalog.json`.
3. Crie um release com:
   - instalador assinado ou com hash;
   - código-fonte;
   - `SHA256SUMS.txt`.
4. Inclua capturas em `games/<slug>/screenshots/`.
5. Rode `python tools/validate_catalog.py`.
6. Abra um Pull Request.

## Escalabilidade

- O catálogo é um único JSON; o site e o launcher o consomem.
- Para muitos jogos, cada tradução pode ter seu próprio repositório e o
  catálogo só aponta para o release (URL + hash).
- O launcher pode filtrar automaticamente pelos AppIDs instalados, o que
  resolve “qual tradução serve no meu PC?”.
- Futuro: catálogo assinado, atualizações delta (como no Prototype) e
  instalação silenciosa com progresso.

## Isolamento de releases (blast radius)

Para reduzir o risco de um único takedown derrubar o hub inteiro:

- O repositório principal mantém catálogo, site, launcher e documentação.
- Jogos de maior risco (ex.: GTA IV) devem ter um **repositório satélite**
  apenas para instalador/release, com o catálogo apontando para a URL do
  release.
- Um DMCA/takedown em um satélite remove apenas aquele jogo; o catálogo
  continua no ar e a entrada pode ser marcada como `deprecated`.
- Releases com apenas patches/deltas são preferíveis; evite arquivos
  derivados grandes no repositório principal.

## Segurança

- HTTPS obrigatório.
- SHA-256 publicado no catálogo, no release e no `SHA256SUMS.txt`.
- Código-fonte e build reproduzível.
- Assinatura de código recomendada (SignPath Foundation para open source,
  OV/EV para projetos comerciais).
- Nenhum arquivo de jogo, crack ou conteúdo pirata.
- Sempre que possível, apenas patches/deltas contra o jogo original
  (`zstd --patch-from`, `bsdiff4`).
- Pedidos de remoção de autores/publishers são atendidos em até 72 horas
  (`TAKEDOWN.md`).
- Projeto gratuito, sem monetização, anúncios ou encurtadores pagos.

