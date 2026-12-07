# Debloat manual: LG 65QNED70BSA (webOS 11.2)

Estes ajustes desligam anúncios, rastreio e lentidão da home da LG. Precisam ser feitos no
controle, na própria TV: a API de rede desta build permite ler as configurações, mas recusa
escrevê-las (testado em 2026-12-07), e sem root não há como automatizar. Faz uma vez, fica feito.

Os nomes de menu são os do webOS 11/24 em português. Se algum estiver com nome um pouco diferente,
a função é a mesma; procure pela palavra-chave.

## 1. Live Plus (ACR, o que mais monitora)
Desliga o reconhecimento automático do que você assiste.
- Configurações (engrenagem) > Geral > Serviços adicionais > **Live Plus** > Desligar.
- No mesmo lugar, se existir **Usar dados de uso / Analytics**, desligar.

## 2. Anúncios e recomendações da home
- Configurações > Geral > Sistema > **Configurações adicionais** (ou "Anúncios") >
  **Limitar rastreamento de anúncios** / **Redefinir ID de publicidade**: ligar o limite.
- Configurações > Geral > Sistema > **Home/Início** > desligar **Recomendações da Home**,
  **Conteúdo em destaque / Trending** e **Reprodução automática de prévia** (autoplay de banner).
- Se aparecer **Home Promotion / Promoções**: desligar.

## 3. Acordos e rastreio (o que corta mais telemetria)
- Configurações > Geral > Sobre esta TV > **Contratos do usuário** (ou Configurações >
  Suporte > Contratos de usuário).
- Deixe marcado só o **obrigatório**. Desmarque os opcionais: publicidade/marketing,
  personalização baseada em visualização, dados de voz, e acordo de "informações adicionais".
  Isso reduz bastante o que a TV envia.

## 4. Home abrindo sozinha ao ligar
- webOS não deixa trocar a home, mas dá para reduzir o atraso:
- Configurações > Geral > Sistema > **Configurações adicionais** > **Início automático**
  (Home Auto Launch / "Iniciar com a Home"): desligar, se existir. Com isso a TV volta para a
  última entrada/app ao ligar, em vez da home pesada.

## 5. Desempenho e energia
- Configurações > Geral > Dispositivos > TV ou Sistema > **Quick Start+ / Início rápido+**: ligar.
  (Liga mais rápido; usa um pouco mais de energia em standby.)
- Configurações > Suporte / Economia de energia > **Economia de energia** > modo **Automático**
  ou **Mínimo** (o modo "eco" atual escurece a imagem; "Mínimo" dá imagem melhor).
  Hoje a sua TV está em modo de imagem **eco** (li pela API).
- Configurações > Imagem > **Modo de imagem**: para o dia a dia, **Cinema** ou **Padrão** costuma
  ser melhor que eco; para jogo no HDMI, **Jogo/Game**.

## 6. Atalho de 1 tecla para a nossa home
- Abra o **Free My TV** (lista de apps).
- Com ele aberto, **segure uma tecla numérica** do controle (ex.: `1`) por alguns segundos.
- A TV pergunta se quer associar aquele número ao app. Confirme.
- A partir daí, segurar `1` de qualquer lugar abre a nossa home em ~0,5s.

## O que NÃO dá, e por quê
- Virar a tela inicial padrão do sistema: só com root (webOS trava o lançador). Decisão sua: sem root.
- Desligar os processos de anúncio/telemetria no nível do sistema: idem, só root.
- Automatizar os itens 1 a 5 por script: a TV recusa escrita de settings pela rede nesta build.

O ganho real de uso vem de: itens 1 a 3 (menos rastreio e anúncio) + item 5 (energia/imagem) +
usar a nossa home leve pelo atalho do item 6 no lugar da home da LG.
