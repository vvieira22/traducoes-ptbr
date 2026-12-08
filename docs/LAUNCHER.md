# Launcher único — visão e protótipo

## Experiência desejada

1. Abrir o launcher.
2. Ele detecta os jogos Steam instalados.
3. Mostra “Tradução disponível” para os que têm entrada no catálogo.
4. Um clique baixa o instalador oficial, confere o SHA-256 e abre o Setup.
5. O Setup detecta a pasta do jogo e aplica a tradução.
6. O launcher mostra “Traduzido”, “Atualizar” ou “Restaurar”.

## Como o protótipo funciona

`launcher/catalog_launcher.py`:

- lê `catalog.json` (raw do GitHub ou local);
- encontra as bibliotecas Steam em `libraryfolders.vdf`;
- lê `appmanifest_*.acf` para obter AppID, nome e pasta;
- cruza com o catálogo pelo `steam_appid`;
- baixa o `installer.url`, confere o `sha256` e executa o Setup elevado.

## Segurança

- Só baixa do domínio/URL declarada no catálogo.
- Confere SHA-256 antes de executar.
- Mostra créditos e fonte.
- Não executa scripts arbitrários nem instala “mods” fora do catálogo.
- O usuário confirma o download/instalação.

## Roadmap

- [ ] Detectar a versão/build do jogo e avisar se a tradução é para outro build.
- [ ] Baixar em segundo plano com barra de progresso.
- [ ] Instalação silenciosa (`/VERYSILENT`) com progresso e rollback.
- [ ] “Verificar atualização” comparando versão do catálogo.
- [ ] “Restaurar original” chamando o desinstalador.
- [ ] Catálogo assinado (minisign/cosign) para evitar troca de URLs/hashes.
- [ ] Suporte a jogos não-Steam (selecionar pasta manualmente).
- [ ] Traduções delta para downloads pequenos (o Prototype já usa esse modelo).
