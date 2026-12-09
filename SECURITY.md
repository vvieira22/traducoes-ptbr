# Segurança

## Modelo de confiança

- Todo download é HTTPS, de um GitHub Release oficial.
- O catálogo publica o **SHA-256** e o tamanho de cada artefato.
- O código-fonte e o build de cada tradução ficam disponíveis.
- O launcher só executa o instalador declarado no catálogo, após conferir o
  SHA-256 e com confirmação do usuário.

## Assinatura de código

Recomendado:

- **SignPath Foundation** — assinatura gratuita para projetos open source;
- certificado **OV** (reputação construída com o tempo) ou **EV** (confiança
  imediata no SmartScreen), de uma CA reconhecida.

O instalador é distribuído sem assinatura no momento; o hash e o fonte são a
verificação primária. Não confie em arquivos de sites aleatórios.

## O que este projeto não faz

- Não distribui arquivos de jogo, cracks ou conteúdo pirata.
- Não executa scripts arbitrários.
- Não baixa de URLs fora do catálogo.
- Não coleta dados pessoais.

## Remoção de conteúdo (takedown)

O projeto remove, de boa-fé, qualquer conteúdo reclamado por autor da
tradução original ou detentor de direitos. O pedido pode ser feito por issue
com o título `[Takedown] <jogo/repositório>` ou pelo perfil do mantenedor no
GitHub. O prazo de remoção é de até **72 horas** após a confirmação.

Detalhes em [`TAKEDOWN.md`](TAKEDOWN.md).

## Sem monetização

O projeto é 100% gratuito. Não há doações, Patreon, Pix, anúncios, paywall,
encurtadores pagos ou qualquer receita vinculada aos downloads. Os ganhos de
terceiros com a tradução original não são apropriados pelo projeto.

## Reportar vulnerabilidades

Abra uma issue privada/security advisory no GitHub ou entre em contato com o
mantenedor. Inclua versão, hash do arquivo, passos para reproduzir e impacto.

## Verificação manual

```powershell
Get-FileHash .\Instalar_Traducao_Prototype_PTBR_Setup.exe -Algorithm SHA256
Get-Content .\SHA256SUMS.txt
```

Compare com o hash publicado no catálogo/release.
