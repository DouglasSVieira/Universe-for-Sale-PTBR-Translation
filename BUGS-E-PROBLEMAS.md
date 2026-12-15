# 🛟 Bugs e problemas — Universe for Sale PT-BR

Só precisa ler esta página se algo der errado. Para instalar, volte ao
[README](README.md).

## Se der problema na instalação

- **O programa não achou o jogo:** use o botão **Procurar** e escolha
  a pasta onde o Universe for Sale está instalado.
- **A busca está demorando:** dá para cancelar e usar o **Procurar**.
- **O Windows avisou "protegeu o computador":** veja a seção
  "É seguro?" abaixo.
- **Instalou, mas o jogo continua em espanhol:** nas opções do jogo,
  selecione **Português** (antes de instalar, essa opção se chamava
  Español).
- **Algo quebrou:** abra o programa de novo e clique em
  **Restaurar backup** para voltar ao original.
- **Não resolveu:** conte o erro como explicado em "Achou um erro?"
  abaixo, com print se der.

## 🔒 É seguro? O Windows vai avisar

Sendo direto: ao abrir o programa no Windows, vai aparecer o aviso
**"O Windows protegeu o computador"** (SmartScreen). Isso acontece
porque o programa é novo e **não tem assinatura digital** — assinar
custa caro, e este é um projeto de fã, gratuito. O aviso é normal
para programa novo e, sozinho, não é prova de vírus.

Para abrir mesmo assim: clique em **Mais informações** e depois em
**Executar assim mesmo**.

**Não se sentiu confortável? Não abra.** Antes de executar, você pode
jogar o `UniverseForSale-PTBR.exe` no
[VirusTotal](https://www.virustotal.com) — ou no antivírus/site em
que você confia — e conferir o resultado com calma. Programas feitos
com PyInstaller (como este) às vezes recebem **falso positivo** de
alguns antivírus, então não prometo "zero detecções": confira e
decida por você.

Para ter certeza de que baixou o arquivo certo, compare o **SHA-256**
do arquivo baixado com o publicado na página da release v1.0.2:

- `universe-for-sale-ptbr-v1.0.2.zip`
  `259f7445d4f846b04cc5796cc2ab6a99528e9d32ee12c68d6a8f47020355e36f`
- `UniverseForSale-PTBR.exe`: hash publicado nas notas da release
  v1.0.2, junto do arquivo.

Transparência total: o **código é aberto** neste repositório —
qualquer pessoa pode ler o `launcher.py`. O programa só mexe nos
arquivos do jogo (com backup dos originais), não pede conta e não
precisa de internet para funcionar.

## ⚠️ Limitações conhecidas

- Nas opções, os valores **NAO/SIM** aparecem sem acento (limitação da
  fonte/imagem do jogo).
- Todo o texto do jogo aparece em maiúsculas e sem acentos, pela fonte
  original — é assim também nos outros idiomas.

## 🐛 Achou um erro? Me conta!

Um print da tela já ajuda muito. Vale contar:

- texto ainda em **espanhol**;
- frase **estranha** ou sem sentido;
- texto **cortado** no balão de diálogo;
- **erro de português**.

### O que mandar

1. **Print ou foto da tela**, se conseguir (no teclado, a tecla
   *Print Screen* copia a tela; depois é só colar).
2. **Onde foi**: o lugar do jogo e quem estava falando.
3. **O que está escrito** e, se souber, **o que deveria ser**.

Exemplo prontinho, é só copiar e trocar:

> **Onde:** Casa de Chá, falando com o Hinon
> **Está escrito:** "NAO QUERO CHA AGORA"
> **Deveria ser:** "NÃO QUERO CHÁ AGORA" — ou só conte que achou estranho

### Como mandar pelo GitHub (passo a passo)

O GitHub é o site onde este projeto mora. Lá, um aviso de erro se
chama **Issue** — pense nela como **um bilhete público para o autor**:
você escreve, eu leio e corrijo nas próximas versões.

1. Crie uma conta grátis em https://github.com/signup (leva 1 minuto,
   só pede e-mail e senha).
2. Volte para a página deste projeto e clique na aba **Issues**, no topo.
3. Clique no botão verde **New issue**.
4. No título, escreva algo simples, por exemplo:
   `Texto em espanhol na Casa de Chá`
5. Na caixa grande, cole o print (se tiver) e conte onde foi, como no
   exemplo acima.
6. Clique em **Submit new issue** para enviar. Pronto!

Obrigado por ajudar a deixar a tradução cada vez melhor! 💙
