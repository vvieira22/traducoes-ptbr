# Grand Theft Auto IV: The Complete Edition — Tradução PT-BR (Steam)

> **Resumo:** antes o release levava ~10 MB de `.gxt`/`.wtd` inteiros; agora leva **~2 MB de patches diferenciais** e não hospeda mais os arquivos do jogo. A tradução final é idêntica.

Tradução em português do Brasil para o **Grand Theft Auto IV: The Complete
Edition** da Steam (AppID 12210, build **14009960**). Cobre o jogo base e as
duas expansões (**The Lost and Damned** e **The Ballad of Gay Tony**),
incluindo menus, celular, internet do jogo, e-mails, objetivos, legendas de
diálogos e fontes com acentos.

- **Versão da tradução:** 1.1
- **Jogo:** Grand Theft Auto IV: The Complete Edition (Steam AppID 12210)
- **Build alvo:** 14009960
- **Textos traduzidos:** 57.383 (34.106 no jogo base + 10.272 em TLAD + 13.005 em TBoGT)
- **Formato:** 8 patches `zstd --patch-from` (~2 MB) sobre os arquivos originais

![Capa](screenshots/00_capa_limpa.png)

## Download

- [Instalador (Setup .exe)](https://github.com/vvieira22/traducoes-ptbr/releases/download/gta-iv-v1.1/Instalar_Traducao_GTA_IV_PTBR_Setup.exe)
- [Código-fonte (.zip) — opcional, para auditoria](https://github.com/vvieira22/traducoes-ptbr/releases/download/gta-iv-v1.1/Traducao_GTA_IV_PTBR_v1.1_Source.zip)
- [Guia da Steam (BBCode pronto para copiar)](GUIA_STEAM.txt)

O `.exe` é o instalador. O `Source.zip` é só para auditoria/build; não é
necessário para jogar. O texto publicado na Steam é mantido em
`GUIA_STEAM.txt`.

Confira os hashes no [manifesto](manifest.json) e no `SHA256SUMS.txt` do
release.

## Como instalar

> **Atualizando da v1.0:** se a tradução antiga já está aplicada, rode
> **“Verificar integridade dos arquivos”** na Steam antes de usar este Setup.
> Assim os arquivos originais são restaurados e o backup da v1.1 é criado
> corretamente.

1. Feche o Grand Theft Auto IV e o Rockstar Games Launcher.
2. Execute o Setup como Administrador.
3. Confirme a pasta do jogo (detectada automaticamente pela Steam; aceita
   tanto `Grand Theft Auto IV` quanto a subpasta `GTAIV`).
4. Clique em **Instalar**. O Setup confere o SHA-256 dos 8 arquivos
   originais, cria um backup local (~10 MB) e aplica os patches.
5. Abra o jogo pela Steam mantendo o idioma configurado como **Inglês
   (English)**.

O instalador **não distribui os arquivos do jogo**: ele contém apenas os
patches de diferença (~2 MB) e o `zstd.exe`.

## Como desinstalar / restaurar

- **Painel de Controle → Programas e Recursos → “Tradução PT-BR - Grand Theft
  Auto IV” → Desinstalar.** O desinstalador restaura os arquivos originais
  a partir do backup.
- Ou use o atalho **Desinstalar a tradução** no Menu Iniciar.
- Ou **Verificar integridade dos arquivos** na Steam.

## O que é alterado

```
Grand Theft Auto IV\GTAIV\
├── common\text\american.gxt
├── pc\textures\
│   ├── fonts.wtd
│   └── fonts_streamed_1.wtd
├── TLAD\
│   ├── common\text\american.gxt
│   └── pc\textures\fonts.wtd
└── TBoGT\
    ├── common\text\american.gxt
    └── pc\textures\
        ├── fonts.wtd
        └── fonts_streamed_1.wtd
```

## O que foi traduzido

- **Grand Theft Auto IV (jogo base):** 34.106 textos traduzidos.
- **The Lost and Damned (TLAD):** 10.272 textos traduzidos.
- **The Ballad of Gay Tony (TBoGT):** 13.005 textos traduzidos.
- Menus, HUD, celular, sites e e-mails in-game, objetivos, legendas de
  diálogos e cutscenes, além de dicionários de fontes acentuadas (`.wtd`).

## Observações

- Mantenha o idioma do jogo em **Inglês (English)** na Steam / Rockstar Games
  Launcher, pois a tradução substitui a tabela `american.gxt`.
- São necessários cerca de **50 MB livres** durante a instalação
  (backup + temporário).
- Instalador **não assinado**; SmartScreen/antivírus pode alertar.
- Verificar integridade na Steam ou atualizar o jogo desfaz a tradução.
  Basta rodar o Setup novamente.
- Requer Windows 10/11 64 bits.

## Créditos

- Tradução original (GTA IV): **GTACentral / Afrânio Bezerra de Souza, Xaplef,
  Vinni e DJ Losada (Adrenaline)**.
- Tradução das expansões (TLAD e TBoGT): **comunidade brasileira / GameVicio**.
- Instalador, patches e backup: comunidade / Vitor Vieira (vvieira22).
- Grand Theft Auto IV: The Complete Edition © Rockstar Games / Take-Two
  Interactive. Todos os direitos reservados.
