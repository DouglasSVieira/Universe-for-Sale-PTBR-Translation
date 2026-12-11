# 🪐 Tradução PT-BR: Universe for Sale

**Status:** TRADUÇÃO COMPLETA — aguardando teste no jogo | **Última atualização:** 10/12/2026

> Projeto de fã para traduzir o jogo de aventura narrativa **Universe for Sale**, da Tmesis Studio, para o Português Brasileiro (PT-BR). O objetivo é tornar a história completa acessível à comunidade brasileira.

> 💙 **Apoie os desenvolvedores.** O jogo já foi distribuído **de graça na Epic Games** e vive entrando em promoção — se puder, compre e apoie a Tmesis Studio. A tradução é gratuita e **não verifica como você conseguiu o jogo**; só pedimos que, se gostar dele, apoie quem fez.

## 🎮 Para jogar em PT-BR (versão final — launcher)

Esta página é o **projeto** (o processo, as ferramentas, os créditos). A versão final para quem só quer jogar é o **launcher**:

1. Baixe o lançamento (release) do projeto no GitHub — é o projeto inteiro zipado.
2. Deixe o idioma do jogo em **espanhol** (o patch substitui os textos em espanhol por PT-BR).
3. Rode o launcher: `python launcher.py` (precisa do Python 3 instalado).
4. O launcher mostra uma janelinha: clique em **Procurar** (ou **Detectar automaticamente**) e escolha a pasta do jogo instalado.
5. Clique em **APLICAR TRADUÇÃO**. O launcher faz backup dos arquivos originais, gera os arquivos traduzidos e copia tudo para a pasta do jogo — sozinho.
6. Abra o jogo e bom jogo! Se quiser voltar ao original, o launcher tem o botão **Restaurar backup**.

> ⚠️ Faça backup dos arquivos originais do jogo antes de qualquer coisa — o launcher já faz isso automaticamente, mas nunca é demais lembrar.

Não precisa entender nada de planilha, script ou JSON. O launcher é o caminho simples. Quem quiser saber o que acontece por trás da tradução, o processo completo está em [`PROCESSO.md`](PROCESSO.md) — vale a leitura, porque traduzir um jogo não é tão fácil quanto parece.

## ✅ Progresso

| Etapa | Status | Detalhes |
| :--- | :--- | :--- |
| Extração de texto | ✅ Completa | Diálogos e arquivos de sistema extraídos dos JSONs originais |
| Tradução — Diálogos | ✅ Completa | 4.392 linhas traduzidas (100%) |
| Tradução — Interações e sistema | ✅ Completa | 31 falas únicas traduzidas (pensamentos, descrições de objetos, placas) |
| Revisão (QC) | ✅ Completa | Verificação automatizada + revisão contextual em 10/12/2026 — 45 correções aplicadas |
| Launcher | ✅ Pronto | Testado em 10/12/2026 (aplicar, gerar patch e restaurar backup) |
| Teste no jogo | ⏳ Pendente | Falta jogar o início com o patch aplicado e conferir os balões |
| Criação do patch | ⏳ Pendente | Aguardando os arquivos `data.json` e `data_fix.json` originais do jogo |

## 🛠️ Como foi feito

1. **Extração** — scripts em Python varrem os arquivos JSON do jogo e geram duas planilhas de trabalho:
   - `TRABALHO_BASE_ESPANHOL.csv` — diálogos (`dlg_choose_es.json` e `dlg_dialoghi_es.json`)
   - `TRABALHO_DATA.csv` — interações de cenário e sistema (`data.json` e `data_fix.json`)
2. **Tradução** — a base de referência é o **espanhol**, não o inglês. A escolha foi deliberada: o espanhol permite uma adaptação mais fluida e um melhor ajuste do texto nos balões de diálogo, evitando cortes. O controle é feito nas planilhas (e no Google Sheets).
3. **Compatibilidade de fonte** — a fonte nativa do jogo (Construct 3) não lida bem com acentos e minúsculas. Na exportação, o texto é convertido para **MAIÚSCULAS e sem acentos** (ex.: "MAMÃE" → "MAMAE") de forma automática. Na planilha, a tradução fica em português normal, com acentos.
4. **Exportação** — o `ATUALIZAR_GAME.bat` executa os dois scripts de exportação (`exportar_limpo.py` para os diálogos e `exportar_data.py` para o sistema) e injeta as traduções nos arquivos da pasta `Translation/`, sem perda de dados.
5. **Revisão (QC)** — verificação automatizada (nenhuma linha vazia, nenhum resto de espanhol, consistência das falas repetidas, tamanho das frases para o balão) e revisão contextual por amostragem. Detalhes e a lista completa de correções estão em [`revisao-universe-for-sale.md`](revisao-universe-for-sale.md).

O processo completo, com números e ferramentas, está documentado em [`PROCESSO.md`](PROCESSO.md).

## 📦 Arquivos do projeto

```
Universe-for-Sale-PTBR-Translation/
├── README.md                          Guia do projeto (este arquivo)
├── PROCESSO.md                        Processo completo, passo a passo
├── revisao-universe-for-sale.md       Relatório da revisão (10/12/2026)
├── launcher.py                        Launcher gráfico — a versão final para os jogadores
├── TRABALHO_BASE_ESPANHOL.csv         Planilha mestre — diálogos (4.392 linhas)
├── TRABALHO_DATA.csv                  Planilha — interações e sistema
├── Translation/
│   ├── dlg_choose_es.json             Escolhas e ramificações (PT-BR)
│   ├── dlg_dialoghi_es.json           Corpo principal dos diálogos (PT-BR)
│   ├── data.json                      Interações e sistema (gerado na exportação)
│   └── data_fix.json                  Interações e sistema (gerado na exportação)
├── exportar_limpo.py                  Exporta os diálogos (maiúsculas, sem acento)
├── exportar_data.py                   Exporta interações e sistema
├── exportar_json.py                   Exporta os diálogos (com acentos, para conferência)
├── importar_data.py                   Extrai os textos de data.json/data_fix.json
├── import json.py                     Extrai os textos dos diálogos
└── ATUALIZAR_GAME.bat                 Executa as duas exportações de uma só vez
```

## 🔧 Instalação manual (alternativa, sem o launcher)

Se preferir fazer na mão em vez de usar o launcher:

1. Instale o jogo (Epic Games Store ou Steam) e deixe o idioma em **espanhol** — o patch substitui os textos em espanhol por PT-BR.
2. Baixe este repositório.
3. Copie os arquivos `data.json` e `data_fix.json` **originais** da pasta do jogo instalado para a pasta `Translation/` do projeto.
4. Execute o `ATUALIZAR_GAME.bat` (ou os scripts `exportar_limpo.py` e `exportar_data.py`). Os arquivos traduzidos serão gerados na pasta `Translation/`.
5. Substitua os arquivos correspondentes na pasta do jogo pelos arquivos gerados.
6. Abra o jogo e confira os balões de diálogo e as interações em PT-BR.

## 👥 Créditos

- **Liderança, tradução e ferramentas:** DouglasSVieira
- **Revisão e QC assistidos por IA:** Muse (Chiclete) — tradução das interações de cenário, revisão de consistência e verificação automatizada (10/12/2026)

A tradução dos diálogos (4.392 linhas) é trabalho autoral do tradutor. O uso de IA na revisão e nas interações de cenário está declarado aqui por transparência.

## 💙 Ajudar o projeto (opcional)

O projeto é gratuito e sempre será — ninguém é obrigado a pagar nada por ele. Se você gostou da tradução e quiser ajudar o tradutor a continuar, pode fazer uma doação via Pix (qualquer valor):

- **Chave Pix:** _(a definir)_

Muito obrigado por baixar, jogar e compartilhar este projeto. A tradução só existe porque tem gente que joga, lê e espalha a palavra.

## ⚠️ Aviso legal

Projeto de fã, sem fins lucrativos. Este repositório **não contém arquivos proprietários do jogo** (como binários ou pacotes), apenas scripts de ferramentas e os arquivos de texto traduzidos, para fins de estudo e colaboração. Universe for Sale © Tmesis Studio. Se você gostou do jogo, compre-o e apoie os desenvolvedores.
