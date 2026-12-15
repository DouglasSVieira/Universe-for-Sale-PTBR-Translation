# 🛠️ Como foi feito — Universe for Sale PT-BR

Esta página é para quem tem curiosidade sobre o processo técnico.
Para baixar e instalar a tradução, volte ao [README](README.md).

## O processo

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

## ⚠️ Limitações conhecidas

- Nas opções, os valores **NAO/SIM** aparecem sem acento (limitação da
  fonte/imagem do jogo).
- Todo o texto do jogo aparece em maiúsculas e sem acentos, pela fonte
  original — é assim também nos outros idiomas.
