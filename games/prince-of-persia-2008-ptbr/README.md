# Prince of Persia (2008) — Tradução PT-BR

> **Resumo:** a tradução brasileira originalmente feita para a versão GOG foi
> reconstruída e **portada para o build atual da Steam** (AppID 19980) — menus,
> interface e 8.092 legendas/diálogos em português, aplicados como **patches
> diferenciais de ~1,9 MB**, sem distribuir arquivos do jogo.

## Downloads

| Arquivo | Tamanho | SHA-256 |
|---------|---------|---------|
| [Instalador (Setup)](https://github.com/vvieira22/traducoes-ptbr/releases/download/prince-of-persia-2008-v1.2/Instalar_Traducao_Prince_of_Persia_2008_PTBR_Setup.exe) | 4,94 MB | `36C40F4F507A36A475A2ACD4C1DABA6FD3C0CB169C7DD296F656CE376EB4C43E` |
| [Código-fonte e patches](https://github.com/vvieira22/traducoes-ptbr/releases/download/prince-of-persia-2008-v1.2/Traducao_Prince_of_Persia_2008_PTBR_v1.2_Source.zip) | 2,57 MB | `CD0B072B756114D34F13E2D6014D9C0B21793C59167F9C86AF55AC02691DD6FC` |

Confira também o `SHA256SUMS.txt` do release.

## Instalação

1. Feche o jogo (e a Steam, se possível).
2. Execute o **Setup** como Administrador.
3. Confirme a pasta do jogo (a Steam é detectada automaticamente).
4. Aguarde: o instalador valida o SHA-256 dos arquivos originais, cria o
   backup em `<instalação>\backup` e aplica os patches.

Requisitos: Windows 10/11 64 bits, jogo da Steam no **build 604** (instalação
atual), ~3 GB livres em disco e ~1,5 GB de memória durante a instalação.

## O que é alterado

| Arquivo | Conteúdo traduzido |
|---------|--------------------|
| `DataPC.forge` | Menus, interface, opções, telas de save/carregamento |
| `DataPC_lod.forge` | Legendas e diálogos (8.092 textos) |

Nenhum arquivo completo do jogo é distribuído. O áudio permanece em inglês.

## Desinstalação

Painel de Controle > Programas e Recursos > **Tradução PT-BR - Prince of
Persia (2008)** > Desinstalar.

O desinstalador restaura os originais **somente se o arquivo atual ainda for
o traduzido**. Se a Steam atualizou o jogo, os arquivos dela são preservados.

## Observações

- **Menu principal** (`MAIN MENU` / `NEW GAME` / `LOAD GAME`), títulos de
  carregamento e alguns avisos (ex.: confirmação de sair) são desenhados pelo
  próprio jogo fora do pacote de localização e permanecem em inglês. Pausa,
  opções, controles, saves, dicas e legendas ficam em português.
- Se o jogo travar no carregamento ao iniciar um New Game, ative o V-Sync no
  launcher (Settings); em alguns PCs não é necessário. Se ainda travar, limite
  o processo a 1 núcleo de CPU no Gerenciador de Tarefas.
- **Verificar integridade dos arquivos** na Steam desfaz a tradução; rode o
  Setup novamente para reaplicar.
- Se a Steam atualizar o jogo, o instalador avisa que o build não é mais
  suportado e **não altera nada**.
- O instalador não é assinado; o código-fonte está no release para auditoria.

## Hashes dos arquivos do jogo

Originais da Steam (build 604):

```
DataPC.forge      7805EA1AF2EE8AC716EB03906FDE513FC0B3CBB3D0FC17B68E9C9BAA6F13A431
DataPC_lod.forge  4AF715CB9A2A6D2BFF228DDD112BBFA984B4763EA5F9CB18753F6DF88BD619C0
```

Traduzidos:

```
DataPC.forge      3D4CA5BD0E6B8DDD3E9845158D0BF3788510D6C809E733702FB4B623C4BC28CA
DataPC_lod.forge  B4F5974C00ADF48C32E4E27FDFE44DB04A2844B8B31E640C0E49F522494F2260
```

## Créditos

- **Tradução original:** Central de Traduções / GameVicio
- **Port para o build da Steam, patches e instalador:** comunidade
- **Jogo:** Prince of Persia (2008) © Ubisoft Entertainment. Projeto não
  oficial, gratuito e sem vínculo com a Ubisoft.
