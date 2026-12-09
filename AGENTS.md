# AGENTS.md — Regras para traduções PT-BR

Este arquivo é a fonte de verdade para qualquer agente que for criar, portar
ou atualizar uma tradução neste repositório. Leia antes de mexer em qualquer
coisa.

## 0. Regras de ouro

- **Não altere o conteúdo traduzido** sem pedido explícito. O trabalho é de
  empacotamento, instalação, arte, catálogo e documentação.
- **Nunca suba arquivos originais do jogo.** Prefira patches/deltas
  (`zstd --patch-from`, `bsdiff4`, etc.). Se o payload for um language pack
  novo (ex.: Alan Wake), documente por que não há delta.
- **Arte sempre limpa.** Nada de “TRADUÇÃO PT-BR” sobreposto em capa, ícone
  ou wizard. Use a arte oficial do jogo; se faltar, corte/estruture a arte
  padrão. O título oficial do jogo pode aparecer; o nosso texto, não.
- **Ícone do instalador = ícone original do executável do jogo** (ou ícone
  oficial da loja). Sem texto “PT-BR” e sem faixas.
- **Wizard = arte oficial limpa**, sem faixas de texto. Se a arte não couber,
  use `contain` + fundo desfocado/escurecido; nunca cubra com texto.
- Tudo em **português do Brasil**, UTF-8. Arquivos `.iss` precisam de **BOM**
  UTF-8 para o Inno Setup ler acentos corretamente.
- Antes de publicar: validar catálogo, testar instalar/desinstalar e conferir
  os hashes.

## 1. Estrutura de pastas

Scratch local (ignorado pelo Git):

```
work/<slug>/                 # tudo que é temporário
work/<slug>/build/           # installer.iss, payload, tools, docs, icon, wizard
work/<slug>/release/         # setup, source zip, SHA256SUMS, LEIA-ME, screenshots
work/<slug>/source_pkg/      # conteúdo do source zip
```

Repositório:

```
games/<slug>/manifest.json   # contrato da tradução (URLs, hashes, notas)
games/<slug>/README.md       # página do jogo (resumo + instalação)
games/<slug>/GUIA_STEAM.txt  # BBCode para a Steam
games/<slug>/RELEASE_NOTES.md
games/<slug>/screenshots/00_capa_limpa.png
catalog.json                 # entrada do jogo no catálogo
index.html                   # site (lê catalog.json)
assets/steam.png             # ícone de plataforma
TAKEDOWN.md                  # política de remoção
```

O `work/` nunca vai para o Git. O release de cada jogo é um GitHub Release.

## 2. Fluxo de uma nova tradução

1. Extraia/analise o pacote original em `work/<slug>/` (REA, 7-Zip, quickbms
   etc. quando necessário).
2. Identifique AppID, build, pasta de instalação e arquivos alterados.
3. Gere patches diferenciais contra os arquivos **originais limpos**:
   `zstd -19 --long=31 --patch-from=<original> <traduzido> -o <patch>.zst`.
   Confira o round-trip (aplicar o patch = arquivo traduzido, byte a byte).
4. Monte o instalador Inno Setup em `work/<slug>/build/`.
5. Teste instalar/desinstalar em uma **cópia** da pasta do jogo (nunca na
   instalação real primeiro).
6. Gere release + source zip e calcule SHA-256.
7. Atualize `games/<slug>/`, `catalog.json`, README raiz, `updated_at`.
8. Rode `python tools/validate_catalog.py`.
9. Publique o release e teste os downloads/hashes.

## 3. Instalador (Inno Setup)

Padrões:

- `AppId` único; `DefaultDirName={autopf}\<Game> PTBR`.
- `PrivilegesRequired=admin`, `ArchitecturesAllowed=x64compatible`,
  `WizardStyle=modern dark`, `Compression=lzma2/ultra64`,
  `SetupLogging=yes`, `CloseApplications=no`.
- Detectar a pasta pelo registro `Steam App <appid>` (HKLM32/HKLM64), com
  fallbacks (`{pf32}\Steam\steamapps\common\...`) e página para escolher
  manualmente.
- Validar o executável e o SHA-256 dos arquivos originais antes de aplicar.
- Fazer backup dos originais em `{app}\backup`.
- Aplicar patches em arquivo temporário, conferir o SHA-256 do resultado e
  só então substituir.
- Em falha, fazer **rollback** e abortar com mensagem clara.
- Na desinstalação, restaurar o backup apenas se o arquivo atual ainda for o
  traduzido; se a Steam já restaurou/atualizou, não mexer.
- Se usar arrays globais, inicializar também no desinstalador com
  `function InitializeUninstall: Boolean;` — `InitializeSetup` não roda no
  uninstaller.
- Teste silencioso: compilar com `/DMyPrivileges=lowest` e rodar com
  `/VERYSILENT /SUPPRESSMSGBOXES /NORESTART /DIR=... /GAMEDIR=...`.

## 4. Arte (capas, ícones, wizards, plataforma)

### Capa do catálogo

- Arquivo: `games/<slug>/screenshots/00_capa_limpa.png`.
- Formato: 1280×720, PNG.
- Fonte: arte oficial da loja, de preferência `capsule_616x353.jpg`
  (`https://cdn.akamai.steamstatic.com/steam/apps/<appid>/capsule_616x353.jpg`)
  ou `library_hero.jpg` / `library_600x900_2x.jpg`.
- **Sem texto sobreposto.** Use `ImageOps.fit` para preencher 1280×720. Se a
  arte oficial tiver o logo do jogo, pode manter; o que não pode é a nossa
  faixa “TRADUÇÃO PT-BR”.

### Ícone do instalador

- Arquivo: `icon.ico` multi-size (16, 24, 32, 48, 64, 128, 256).
- Fonte preferida: **ícone original do executável do jogo** (`<Game>.exe`).
  Extraia com `work/art_fix/extract_icon.py` (pefile) ou equivalente.
- Se não houver executável/ícone: use o ícone oficial da loja (ex.: GOG
  `images.gog-statics.com/..._icon.png`) ou um recorte quadrado da arte
  oficial.
- **Nunca** adicione “PT-BR” ou faixas ao ícone.

### Wizard / wizard small

- `wizard.bmp`: 164×314; `wizard_small.bmp`: 55×55.
- Use arte oficial limpa (capa/boxart). Para portrait:
  `ImageOps.fit` no boxart; se o título for cortado, use `ImageOps.contain`
  + fundo desfocado/escurecido da mesma arte.
- Não adicione faixas “TRADUÇÃO PT-BR”, “Complete Edition • Steam” etc.
- O `wizard_small.bmp` pode ser o ícone do jogo reduzido sobre fundo escuro.

### Ícone de plataforma

- `assets/steam.png` (oficial, quadrado). No futuro: `assets/gog.png`,
  `assets/epic.png` etc.
- Cada jogo no `catalog.json` deve ter `"platform": "steam"` (ou a plataforma
  correspondente).
- `index.html` mapeia `PLATFORM_ICONS` e renderiza o ícone no canto inferior
  direito do card.

### Card do site

- `highlight`: uma linha curta com a **principal diferença** (ex.:
  “De 2,66 GB da tradução original para um instalador de 4,6 MB — cerca de
  550× menor.”).
- `summary`: o que a tradução cobre, sem repetir o highlight.
- Efeito de hover: zoom sutil no card/capa; **não** mudar a cor da borda.
- Respeitar `prefers-reduced-motion`.

## 5. Catálogo e documentação

- `catalog.json` é a fonte de verdade do site. Atualize `version`, `build`,
  `installer`, `source`, `manifest`, `screenshots`, `summary`, `highlight`,
  `platform`, `credits`.
- `games/<slug>/manifest.json`: mesmos hashes/tamanhos do catálogo; inclua
  `changelog` com a versão nova.
- `README.md` do jogo: um bloco `> **Resumo:** ...` no topo com a mudança
  principal, depois downloads, instalação, desinstalação, o que é alterado e
  créditos.
- README raiz: linha na tabela e status.
- `RELEASE_NOTES.md`: destaques, assets, hashes, requisitos, créditos, notas.
- `GUIA_STEAM.txt`: BBCode, sem links diretos bloqueados pela Steam.
- Créditos sempre: tradução original, port/adaptação, jogo e publisher.
- `TAKEDOWN.md`: remoção em até 72h a pedido de autor/detentor.

## 6. Versionamento (`X.Y` — sempre 2 números)

Para manter a leitura simples e honesta para o usuário final, use **apenas
dois números (`X.Y`)** — ex.: `1.0`, `1.1`, `1.2`, `2.0`. **Nunca** use três
dígitos (`1.0.1`, `1.0.2`).

- **`1.0` — Reempacotamento fiel (sem mudança na tradução nem ganho estrutural):**
  quando a tradução original já funciona no build atual e o trabalho do hub
  foi apenas empacotar em um instalador Inno Setup auditável, com detecção da
  Steam, backup/restauração e créditos (ex.: **Alan Wake `1.0`**, *language
  pack* original mantido intacto).
- **`1.1`, `1.2`... — Evolução técnica ou de conteúdo real:**
  use já na estreia (`1.1`) quando o projeto entrega um **ganho concreto além
  do instalador** sobre o pacote histórico, ou ao lançar uma atualização
  funcional depois da `1.0` consolidada:
  1. **Port / adaptação de build ou textos novos** (ex.: **Prototype `1.1`** —
     adaptação para o update 2025 da Steam + TextBible 100%).
  2. **Conversão para patches diferenciais / redução drástica ou remoção de
     assets do jogo** (ex.: **Fahrenheit `1.1`** — 2,66 GB → 4,9 MB; **GTA IV
     `1.1`** — `.gxt`/`.wtd` + backups brutos → ~2 MB de patches unificando a
     *Complete Edition*).
  3. **Correção funcional pós-lançamento** que muda o que é aplicado no jogo
     ou adiciona suporte a um novo patch da Steam.
- **`2.0` — Retradução ou revisão completa:** nova tradução feita do zero ou
  revisão integral do texto.
- **Ajustes cosméticos ou de empacotamento sem impacto nos arquivos do jogo**
  (troca de ícone, capa, wizard, texto de README ou encoding do assistente):
  **não sobem versão**. Recompile na mesma versão (`1.0` continua `1.0`, `1.1`
  continua `1.1`), substitua os assets do release daquela tag e atualize o
  SHA-256/tamanho no `catalog.json` e `manifest.json`.

## 7. Release

- Tag: `<slug>-v<versão>` (ex.: `alan-wake-v1.0`, `fahrenheit-v1.1`).
- Assets: setup, source zip, `SHA256SUMS.txt`, `LEIA-ME.txt`.
- Nunca subir `.gxt`, `.wtd`, `.rmdp`, `.bin`, áudio, texturas ou executáveis
  originais do jogo.
- Se uma versão antiga ainda hospeda arquivos completos do jogo ou uma tag foi
  substituída, **apague o release/tag antigo** depois de publicar a versão
  correta.
- Verifique os hashes baixando os assets publicados.
- Projeto gratuito: sem Pix, Patreon, anúncios, paywall ou encurtadores.

## 8. Checklist de QA

- [ ] `python tools/validate_catalog.py` passa.
- [ ] Versão segue a regra `X.Y` (`1.0` = reempacotamento fiel; `1.1+` = evolução técnica/conteúdo real; sem `1.0.1`).
- [ ] Instalação em pasta fake: arquivos traduzidos batem com o manifesto.
- [ ] Backup contém os originais corretos.
- [ ] Desinstalação restaura os originais (ou não mexe se a Steam já mudou).
- [ ] Setup contém “Tradução” em UTF-16 (sem `TraduÃ§Ã£o`).
- [ ] `.iss` está em UTF-8 com BOM.
- [ ] Capa 1280×720 sem texto sobreposto.
- [ ] Ícone é o original do jogo (sem “PT-BR”).
- [ ] Wizard 164×314 e wizard small 55×55 sem faixas de texto.
- [ ] Card tem `highlight`, `summary`, `platform` e ícone no canto.
- [ ] GitHub Pages buildou (`gh api repos/<owner>/<repo>/pages/builds/latest`).
- [ ] Downloads do release batem com os hashes do catálogo/manifesto.

## 9. Proibido

- Versões com 3 dígitos (`1.0.1`, `1.0.2`) ou subir `1.1` só por troca cosmética de arte/ícone.
- Texto “TRADUÇÃO PT-BR”/“PT-BR” sobreposto em capa, ícone ou wizard.
- Ícone customizado com texto.
- Arquivos completos do jogo no repositório ou no release quando um delta é
  possível.
- Alterar o conteúdo traduzido sem pedido.
- Monetização de qualquer tipo.
- Publicar sem testar instalar/desinstalar.
