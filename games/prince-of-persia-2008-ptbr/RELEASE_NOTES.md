# Prince of Persia (2008) — Tradução PT-BR v1.1

## Destaques

- **Port para a Steam**: a tradução original foi feita para a versão GOG e não
  funcionava no build atual da Steam. Esta versão reconstrói os pacotes de
  localização na estrutura exata do build da Steam.
- **Menus e interface** + **8.092 legendas/diálogos** em português.
- **Patches diferenciais**: ~1,9 MB para dois arquivos que somam ~1,31 GB,
  sem distribuir nenhum arquivo completo do jogo.
- **Instalador auditável**: detecta a Steam (AppID 19980), valida SHA-256 dos
  originais, faz backup, aplica os patches, verifica o resultado e faz
  rollback em caso de erro.
- **Desinstalação segura**: restaura os originais apenas se o arquivo atual
  ainda for o traduzido (não sobrescreve atualização da Steam).

## Assets

| Asset | SHA-256 | Tamanho |
|-------|---------|---------|
| `Instalar_Traducao_Prince_of_Persia_2008_PTBR_Setup.exe` | `E6A46CFA64B38426185B1EF347896EC9BF57ABC7A9DDE5F997F48F92C76FC8D2` | 4.942.238 |
| `Traducao_Prince_of_Persia_2008_PTBR_v1.1_Source.zip` | `D9F9B7D3FABCEF5853B6812E3D1DDB234FA8056EA1415A893D7B2673CC3DAD04` | 3.589.354 |
| `SHA256SUMS.txt` | — | — |
| `LEIA-ME.txt` | — | — |

## Patches

```
DataPC.forge.zst        12.220 bytes   (menu/interface)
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
DataPC.forge      602DDFB6C931ED485423110E3172D2F028A64AF78BCE17F414718CA9D1C5495D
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
