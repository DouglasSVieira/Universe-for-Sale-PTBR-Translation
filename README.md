# 🪐 Universe for Sale — Tradução PT-BR

**Status:** ✅ TRADUÇÃO COMPLETA E TESTADA NO JOGO | **Versão:** 1.0.1 | **Atualizado:** 13/12/2026

Projeto de fã que traduz **Universe for Sale**, da Tmesis Studio, para o
Português Brasileiro: diálogos, interações, menus e tela de opções.

![Menu de opções em português](capturas/01-opcoes-ptbr.jpg)

> 📷 Na foto aparece **Português** porque a tradução ocupa o lugar do
> espanhol: antes de instalar, a opção se chama **Español**; depois de
> instalar, a mesma opção vira **Português**.

![Casa de Chá Hinon](capturas/03-casa-de-cha.jpg)

![Criando um universo](capturas/08-criando-universo.jpg)

> 🎬 **Vídeo de apresentação (59s):** baixe
> `universe-for-sale-ptbr-divulgacao-v2.mp4` nos arquivos da [release v1.0](https://github.com/DouglasSVieira/Universe-for-Sale-PTBR-Translation/releases/tag/v1.0) (o programa atual é a v1.0.1, em Releases).

> 💙 **Apoie os desenvolvedores.** O jogo já foi distribuído de graça na
> Epic Games e vive entrando em promoção. A tradução é gratuita e **não
> verifica como você conseguiu o jogo**; se puder e gostar, compre e apoie
> a Tmesis Studio.

## 🎮 Como instalar

1. Na página de **Releases**, baixe o arquivo do seu sistema:
   - **Windows:** `UniverseForSale-PTBR.exe` (arquivo separado, direto
     na release — não está dentro do zip)
   - **Linux:** `universe-for-sale-ptbr-v1.0.1.zip`, descompacte e use o
     `UniverseForSale-PTBR-linux` de dentro dele
2. Abra o programa.
3. O programa procura o jogo sozinho ao abrir (Steam, Epic, Heroic,
   GOG e, se precisar, vasculha os discos — pode demorar um pouco,
   dá para cancelar). Confira a pasta encontrada e clique em
   **APLICAR TRADUÇÃO**. Se ele não achar, use o botão **Procurar**.
4. Abra o jogo e, nas opções, selecione **Português**. Pronto.
   (A tradução ocupa o lugar do espanhol: antes de instalar, essa
   opção se chama **Español**; depois de instalar, ela vira
   **Português**. Se o jogo já estava em Español antes, ele já está
   no lugar certo.)

O programa faz backup dos arquivos originais sozinho. Para voltar ao
original, abra ele de novo e clique em **Restaurar backup**.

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
do arquivo baixado com o publicado aqui (v1.0.1):

- `UniverseForSale-PTBR.exe`
  `1a647fbad1e37219eabb97a16c3e23cbde51b89f51344654620071ebf655d4ce`
- `universe-for-sale-ptbr-v1.0.1.zip`
  `cd89697e9ab5171b5f750cb70d15aced91dd57258d5f67db85fd6e72bbf610dd`

Transparência total: o **código é aberto** neste repositório —
qualquer pessoa pode ler o `launcher.py`. O programa só mexe nos
arquivos do jogo (com backup dos originais), não pede conta e não
precisa de internet para funcionar.

## ✅ Progresso

| Etapa | Status | Detalhes |
| :--- | :--- | :--- |
| Extração de texto | ✅ Completa | Diálogos e sistema extraídos dos JSONs originais |
| Tradução — Diálogos | ✅ Completa | 4.392 linhas traduzidas (100%) |
| Tradução — Interações e sistema | ✅ Completa | 31 falas únicas (pensamentos, objetos, placas) |
| Menus e opções | ✅ Completa | Menu principal, cardápio de chás e opções em PT-BR |
| Revisão (QC) | ✅ Completa | Verificação automatizada + revisão contextual — 45 correções |
| Programa | ✅ Pronto | Executável de um clique, com backup e restauração; não precisa instalar nada |
| Teste no jogo | ✅ Feito | Joguei e gravei 46 min em 13/12/2026: menus, diálogos e balões em português, sem espanhol restante encontrado |

## 🖼️ Mais capturas

![Intro da Lila](capturas/02-intro-lila.jpg)
![Diálogo do Hinon](capturas/04-dialogo-hinon.jpg)
![Diálogo com cliente](capturas/05-dialogo-cliente.jpg)
![Diálogo do encapuzado](capturas/06-dialogo-encapuzado.jpg)
![Diálogo do Bandar](capturas/07-dialogo-bandar.jpg)

## 🛠️ Como foi feito

1. **Extração** — scripts em Python varrem os JSONs do jogo e geram as
   planilhas de trabalho (`TRABALHO_BASE_ESPANHOL.csv` e `TRABALHO_DATA.csv`).
2. **Tradução** — a base é o **espanhol**, não o inglês: adaptação mais
   fluida e melhor ajuste nos balões de diálogo.
3. **Fonte do jogo** — a fonte nativa (Construct 3) não lida bem com
   acentos; na exportação o texto vira **MAIÚSCULAS sem acentos**
   ("MAMÃE" → "MAMAE"). Na planilha, a tradução fica em português normal.
4. **Menus são imagens** — menu e opções são sprites por idioma; as
   versões em PT-BR foram editadas sobre a faixa do espanhol, com a fonte
   do próprio jogo, e o launcher as aplica junto.
5. **Revisão (QC)** — nenhuma linha vazia, nenhum resto de espanhol,
   consistência e tamanho dos balões. Detalhes em
   [`revisao-universe-for-sale.md`](revisao-universe-for-sale.md) e processo
   completo em [`PROCESSO.md`](PROCESSO.md).

O programa é um executável único, com tudo embutido.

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

## 👥 Créditos

- **Tradução:** Douglas Smolareck Vieira (DouglasSVieira no GitHub) —
  a tradução inteira foi feita por ele, incluindo diálogos, interações,
  menus e opções, além do teste no jogo.
- **Revisão e montagem do programa, com ajuda de IA:** Muse
  (Chiclete) — revisão de consistência, verificação automatizada e
  ajuda na montagem do programa/launcher.

A tradução (4.392 linhas de diálogo) é trabalho autoral do tradutor.
A IA ajudou só na revisão e na montagem do programa, declarado por
transparência.

## 💙 Ajudar o projeto (opcional)

O projeto é gratuito e sempre será. Se você gostou e quiser ajudar o
tradutor a continuar traduzindo jogos, uma doação via Pix é bem-vinda —
é só clicar no botão **"Doar com Pix (opcional)"** dentro do programa:
abre um QR Code para escanear com o app do banco e um botão para
copiar a chave — ninguém precisa digitar nada. Obrigado por jogar e
compartilhar!

## ⚠️ Aviso legal

Projeto de fã, sem fins lucrativos. Não contém arquivos proprietários do
jogo, apenas textos traduzidos, imagens de menu editadas e ferramentas.
Universe for Sale © Tmesis Studio.
