# Prince of Persia (2008) — Tradução PT-BR v1.1

## Destaques

- **Port para a Steam**: a tradução original foi feita para a versão GOG e não
  funcionava no build atual da Steam. Esta versão reconstrói os pacotes de
  localização na estrutura exata do build da Steam.
- **Menus de pausa/opções/controles/combos/saves e 8.092 legendas/diálogos**
  em português.
- **Patches diferenciais**: ~1,9 MB para dois arquivos que somam ~1,31 GB,
  sem distribuir nenhum arquivo completo do jogo.
- **Instalador auditável**: detecta a Steam (AppID 19980), valida SHA-256 dos
  originais, faz backup, aplica os patches, verifica o resultado e faz
  rollback em caso de erro.
- **Desinstalação segura**: restaura os originais apenas se o arquivo atual
  ainda for o traduzido.

## Limitações e aviso

**Launcher e menu principal permanecem em inglês, por motivos de DRM.**

**Em caso de crash ao iniciar, habilite o V-Sync.**

- **Launcher da Ubisoft** (`Launch the game` / `Settings` / `Quit`) é um
  programa separado do jogo e **permanece em inglês**.
- **Menu principal** (`MAIN MENU` / `NEW GAME` / `LOAD GAME` / `OPTIONS` /
  `EXTRAS` / `QUIT`) e **títulos de carregamento** são desenhados pelo
  executável/UI proprietária. Traduzi-los exigiria alterar o executável (DRM
  da Steam) e assets do jogo — não fazemos isso por **direitos autorais** e
  para não quebrar a Steam. Essas partes permanecem em inglês.
- **Travamento no New Game em PCs mais novos**: ative o **V-Sync** no launcher
  (Settings). É a correção conhecida para o crash/travamento no carregamento.
  Em alguns PCs não é necessário; o instalador **não altera** essa opção.
  Se ainda travar, limite o processo a 1 núcleo de CPU no Gerenciador de
  Tarefas.

## Assets

| Asset | SHA-256 | Tamanho |
|-------|---------|---------|
| `Instalar_Traducao_Prince_of_Persia_2008_PTBR_Setup.exe` | `ED5EDD69C45DB748017F4272E2ACCAC3F34C063C1EF690A5C5A8D0DC08C7111C` | 4.941.500 |
| `Traducao_Prince_of_Persia_2008_PTBR_v1.1_Source.zip` | `3718FFAEC94E12DCC890397315282482C3B4D952E4714AE75BAB0103DC234D1C` | 2.562.115 |
| `SHA256SUMS.txt` | — | — |
| `LEIA-ME.txt` | — | — |

## Patches

```
DataPC.forge.zst        11.567 bytes   (menus de pausa/opções/controles/saves)
DataPC_lod.forge.zst 1.861.872 bytes   (legendas/diálogos)
```

Aplicados com `zstd -d --long=31 --patch-from=<original> <patch> -o <saída>`.

## Hashes

Originais (Steam build 604):

```
DataPC.forge      7805EA1AF2EE8AC716EB03906FDE513FC0B3CBB3D0FC17B68E9C9BAA6F13A431
DataPC_lod.forge  4AF715CB9A2A6D2BFF228DDD112BBFA984B4763EA5F9CB18753F6DF88BD619C0
```

Traduzidos:

```
DataPC.forge      3D4CA5BD0E6B8DDD3E9845158D0BF3788510D6C809E733702FB4B623C4BC28CA
DataPC_lod.forge  B4F5974C00ADF48C32E4E27FDFE44DB04A2844B8B31E640C0E49F522494F2260
```

## Requisitos

- Windows 10/11 64 bits
- Prince of Persia (2008) na Steam (AppID 19980), build 604
- Executar o Setup como Administrador
- ~3 GB livres em disco e ~1,5 GB de memória durante a instalação

## Créditos

- Tradução original: Central de Traduções / GameVicio
- Port para Steam, patches e instalador: comunidade
- Prince of Persia (2008) © Ubisoft Entertainment
