# Fahrenheit: Indigo Prophecy Remastered — Tradução PT-BR (Steam)

> **Resumo:** de 2,66 GB da tradução original para um instalador de 4,9 MB (2,3 MB de patches) — cerca de 500× menor.

Tradução em português do Brasil para o **Fahrenheit: Indigo Prophecy
Remastered** da Steam (AppID 312840). Inclui textos, legendas, menus,
objetivos e interface.

- **Versão da tradução:** 1.1
- **Jogo:** Fahrenheit: Indigo Prophecy Remastered (Steam AppID 312840)
- **Build alvo:** 1134738
- **Formato:** patches diferenciais (`zstd --patch-from`) + `override.txt`
- **Tamanho dos patches:** ~2,3 MB
- **Backup durante a instalação:** ~2,6 GB

![Capa](screenshots/00_capa_limpa.png)

## Download

- [Instalador (Setup .exe)](https://github.com/vvieira22/traducoes-ptbr/releases/download/fahrenheit-v1.1/Instalar_Traducao_Fahrenheit_PTBR_Setup.exe)
- [Código-fonte (.zip) — opcional, para auditoria](https://github.com/vvieira22/traducoes-ptbr/releases/download/fahrenheit-v1.1/Traducao_Fahrenheit_PTBR_v1.1_Source.zip)
- [Guia da Steam (BBCode pronto para copiar)](GUIA_STEAM.txt)

O `.exe` é o instalador. O `Source.zip` é só para auditoria/build; não é
necessário para jogar.

## Como instalar

1. Feche o Fahrenheit.
2. Execute o Setup como Administrador.
3. Confirme a pasta do jogo (detectada automaticamente pela Steam:
   `steamapps\common\Kelvin`).
4. Clique em **Instalar**. O Setup confere os arquivos originais, cria um
   backup (~2,6 GB) e aplica os patches.
5. Abra o jogo pela Steam.

O instalador **não distribui os arquivos do jogo**: ele contém apenas os
patches de diferença e o `override.txt` traduzido.

## Como desinstalar / restaurar

- **Painel de Controle → Programas e Recursos → “Tradução PT-BR -
  Fahrenheit Indigo Prophecy Remastered” → Desinstalar.** O desinstalador
  restaura os arquivos originais a partir do backup.
- Ou use o atalho **Desinstalar a tradução** no Menu Iniciar.
- Ou **Verificar integridade dos arquivos** na Steam.

## O que é alterado

```
Kelvin\
├── BigFile_PC.dat
├── BigFile_PC.d01
├── BigFile_PC.d02
├── BigFile_PC.d03
└── override.txt
```

## O que foi traduzido

- Textos, legendas, menus, objetivos e interface.
- Textos complementares do Remastered via `override.txt`.
- Tradução original da **Tribo Gamer** (2012), portada para o Remastered por
  **_RyanRafael** (2023).

## Observações

- Instalador **não assinado**; SmartScreen/antivírus pode alertar.
- Verificar integridade na Steam ou atualizar o jogo desfaz a tradução.
  Basta rodar o Setup novamente.
- São necessários cerca de **5 GB livres** durante a instalação
  (backup + arquivo temporário).
- Requer Windows 10/11 64 bits.

## Créditos

- Tradução original: **Tribo Gamer / Roberto Vinicius** (2012).
- Port para o Remastered: **_RyanRafael** (2023).
- Instalador, patches e backup: comunidade / Vitor Vieira (vvieira22).
- Fahrenheit: Indigo Prophecy Remastered © Quantic Dream / Aspyr Media.
