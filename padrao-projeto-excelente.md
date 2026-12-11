# Padrão de projeto excelente — tradução de fã

O padrão que um projeto de tradução precisa atingir para alguém olhar e dizer "caraca, que projeto foda" — e compartilhar, mesmo sem jogar o jogo. Este documento é o modelo a seguir em todos os projetos de tradução (Universe for Sale, Lethal Company, L'Aigle e os próximos).

## A régua

Um projeto excelente faz três coisas:

1. **Qualquer pessoa consegue jogar** — baixar, instalar e jogar sem entender nada de técnica.
2. **Qualquer pessoa confia** — dá pra ver que funciona, que foi testado, e que o que está escrito é verdade.
3. **Qualquer pessoa quer compartilhar** — a página é bonita, a história do projeto é interessante e dá vontade de mostrar pros outros.

## Os 7 pilares

### 1. Prova de que funciona (o mais importante)

Sem isso, todo o resto é promessa.

- [ ] Patch aplicado no jogo de verdade, com os arquivos originais do jogo
- [ ] Abertura do jogo jogada do início ao fim com o patch (pelo menos as primeiras horas)
- [ ] Checagem de balões: nenhum texto estourando a caixa, nenhuma fala cortada
- [ ] 3 a 6 prints do jogo traduzido na página (abertura, uma fala marcante, uma tela de escolha, uma interação)
- [ ] Se possível, um vídeo curto (30–60 s) do jogo rodando em PT-BR
- [ ] Lista honesta de problemas conhecidos (o que ainda não está perfeito, e o que vai ser corrigido)

**Universe for Sale:** ⏳ pendente — falta o teste no jogo e os prints.

### 2. Instalação sem atrito

O jogador não deve precisar entender nada. O ideal é: baixar, clicar, jogar.

- [ ] Um único download (release com o zip completo)
- [ ] Instalação em poucos cliques, com detecção automática da pasta do jogo
- [ ] Detecção automática testada com os nomes reais das pastas (Steam/Epic/Heroic)
- [ ] Backup automático dos arquivos originais + botão de restaurar
- [ ] Requisitos escritos na página, sem surpresa (versão do jogo, idioma a selecionar, espaço em disco)
- [ ] Se precisar de Python: explicar como instalar, com link — ou, melhor ainda, entregar um `.exe` (PyInstaller, no Windows) para não precisar de Python

**Universe for Sale:** launcher pronto e testado com pasta simulada; falta testar com o jogo real e confirmar os nomes das pastas. O `.exe` fica para depois do primeiro release.

### 3. Apresentação (o fator "caraca")

A primeira tela da página vende o projeto.

- [ ] Imagem de capa no topo do README (arte do jogo + selo PT-BR)
- [ ] Frase curta no topo: o que é o jogo, por que jogar, o que a tradução cobre ("100% dos textos, X linhas")
- [ ] Galeria de prints do jogo traduzido
- [ ] Resumo curto em inglês no topo (para visitantes e recrutadores de fora)
- [ ] Selos de status (versão, tradução completa, licença)
- [ ] Tabela de progresso honesta (o que está pronto, o que falta — sem prometer o que não existe)

**Universe for Sale:** ⏳ pendente — falta a capa, os prints e o resumo em inglês.

### 4. Confiança

- [ ] Versão numerada (0.9 enquanto não testado no jogo; 1.0 só depois do teste)
- [ ] Changelog (o que mudou em cada versão)
- [ ] Problemas conhecidos listados, não escondidos
- [ ] Créditos honestos: quem traduziu, quem revisou, o que a IA fez e o que não fez
- [ ] Arquivo de licença no repositório (o código das ferramentas pode ser MIT; a tradução é obra derivada de fã, com aviso de que pertence aos donos do jogo)
- [ ] Link para as lojas oficiais do jogo (Steam/Epic), para quem quiser adquirir

**Universe for Sale:** créditos e processo prontos; faltam versão 1.0 (pós-teste), changelog, licença e links das lojas.

### 5. Posição sobre o jogo e os desenvolvedores

- O jogo já foi distribuído **de graça na Epic Games** e vive entrando em promoção.
- A tradução **não verifica como a pessoa conseguiu o jogo** e não proíbe ninguém de usar.
- O pedido é: **se puder, compre e apoie os desenvolvedores** (Tmesis Studio). Quem gostou do jogo, apoia quem fez.
- A tradução é gratuita, sem fins lucrativos, e sempre será — doação é opcional, nunca obrigatória.

**Universe for Sale:** ✅ posição definida em 10/12/2026; README e launcher atualizados com esse texto.

### 6. Divulgação (para o projeto ser encontrado e compartilhado)

- [ ] Release no GitHub com o zip + changelog
- [ ] Tópicos (tags) no repositório: `portuguese`, `brazilian-portuguese`, `fan-translation`, nome do jogo
- [ ] Texto curto de anúncio pronto para copiar e colar (o que é, o que cobre, link do release)
- [ ] Postar onde a comunidade do jogo está: hub da Steam, Discord do jogo/estúdio, Reddit, grupos brasileiros de tradução de jogos
- [ ] Responder quem comentar e anotar os erros que reportarem — cada correção vira uma nova versão

**Universe for Sale:** ⏳ pendente — só depois do release.

### 7. O projeto como modelo (o padrão reutilizável)

Cada projeto novo começa copiando esta estrutura — não do zero.

```
<nome-do-jogo>-PTBR/
├── README.md                  Página do projeto (jogadores + visitantes)
├── PROCESSO.md                Como foi feito, passo a passo (leitores + recrutadores)
├── revisao-<jogo>.md          Relatório da revisão (o que foi corrigido e por quê)
├── launcher.py                Instalador gráfico (reutilizável — só muda a config do jogo)
├── TRABALHO_*.csv             Planilhas de tradução
├── Translation/               Arquivos traduzidos
├── <scripts de exportação>    Ferramentas do projeto
└── LICENSE                    Licença das ferramentas
```

E o checklist de cada projeto, sempre na mesma ordem:

1. Extração → 2. Tradução → 3. Revisão/QC → 4. Launcher → 5. Teste no jogo + prints → 6. Release → 7. Divulgação → 8. Correções da comunidade (novas versões)

## Diferenças por projeto

- **Universe for Sale:** patch por substituição de arquivos JSON; launcher com seleção de pasta; base espanhol.
- **Lethal Company:** tradução via mod (BepInEx + BaconTranslations); distribuição como mod, não como patch de arquivos; a instalação é outra (pasta `BepInEx/plugins`), e o launcher precisaria de uma versão adaptada.
- **L'Aigle (Mount & Blade: Warband):** tradução por cópia de arquivos para a pasta de idioma; o "launcher" aqui é mais um guia de instalação do que um programa — ou uma versão simples do instalador.

O padrão é o mesmo; o que muda é o mecanismo de instalação de cada jogo.

## Ordem de trabalho (Universe for Sale)

1. Teste no jogo + prints (bloqueia tudo)
2. Publicar no GitHub (estrutura plana, README novo, release com zip)
3. Preencher a chave Pix ou tirar a seção de doação
4. Capa, resumo em inglês, links das lojas, licença, changelog
5. Divulgação
6. `.exe` do launcher (depois do primeiro release)
