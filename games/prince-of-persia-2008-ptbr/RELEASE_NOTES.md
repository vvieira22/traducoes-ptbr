# Prince of Persia (2008) — Tradução PT-BR v1.2

## Destaques

- **Port para a Steam**: a tradução original foi feita para a versão GOG e não
  funcionava no build atual da Steam. Esta versão reconstrói os pacotes de
  localização na estrutura exata do build da Steam.
- **Menus de pausa/opções/controles, saves, dicas e 8.092 legendas/diálogos**
  em português. O menu principal (`MAIN MENU` / `NEW GAME` / `LOAD GAME`),
  títulos de carregamento e alguns avisos (ex.: confirmação de sair) são
  desenhados pelo jogo fora do pacote de localização e permanecem em inglês.
- **Patches diferenciais**: ~1,9 MB para dois arquivos que somam ~1,31 GB,
  sem distribuir nenhum arquivo completo do jogo.
- **Instalador auditável**: detecta a Steam (AppID 19980), valida SHA-256 dos
  originais, faz backup, aplica os patches, verifica o resultado e faz
  rollback em caso de erro.
- **Atualização da 1.1**: o instalador reconhece os arquivos da versão 1.1 e
  aplica um delta 1.1 → 1.2.
- **Travamento no New Game**: se acontecer, ative o V-Sync no launcher
  (Settings); em alguns PCs não é necessário. O instalador não altera essa
  opção.

## Assets

| Asset | SHA-256 | Tamanho |
|-------|---------|---------|
| `Instalar_Traducao_Prince_of_Persia_2008_PTBR_Setup.exe` | `36C40F4F507A36A475A2ACD4C1DABA6FD3C0CB169C7DD296F656CE376EB4C43E` | 4.944.745 |
| `Traducao_Prince_of_Persia_2008_PTBR_v1.2_Source.zip` | `CD0B072B756114D34F13E2D6014D9C0B21793C59167F9C86AF55AC02691DD6FC` | 2.565.604 |
| `SHA256SUMS.txt` | — | — |
| `LEIA-ME.txt` | — | — |

## Patches

```
DataPC.forge.zst              11.567 bytes   (menu/pausa/opções)
DataPC_v11_to_v12.zst          9.098 bytes   (atualização 1.1 -> 1.2)
DataPC_lod.forge.zst       1.861.872 bytes   (legendas/diálogos)
```

Aplicados com `zstd -d --long=31 --patch-from=<arquivo atual> <patch> -o <saída>`.

## Hashes

Originais (Steam build 604):

```
DataPC.forge      7805EA1AF2EE8AC716EB03906FDE513FC0B3CBB3D0FC17B68E9C9BAA6F13A431
DataPC_lod.forge  4AF715CB9A2A6D2BFF228DDD112BBFA984B4763EA5F9CB18753F6DF88BD619C0
```

Traduzidos (1.2):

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
