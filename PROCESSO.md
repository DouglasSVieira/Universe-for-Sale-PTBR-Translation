# Processo — Tradução PT-BR: Universe for Sale

Registro completo de como o projeto foi feito: o que foi traduzido, com quais ferramentas, quais decisões foram tomadas e o que ainda falta. Para quem quiser entender, revisar ou continuar o trabalho.

## 1. O jogo e o ponto de partida

- **Jogo:** Universe for Sale, da Tmesis Studio (visual novel / point-and-click, motor Construct 3)
- **Idiomas originais no jogo:** italiano, inglês, francês e espanhol
- **Objetivo:** tradução de fã completa para PT-BR, gratuita, feita para a comunidade brasileira
- **Repositório:** `DouglasSVieira/Universe-for-Sale-PTBR-Translation`
- **Período de trabalho:** dezembro de 2025 (tradução dos diálogos) e 10/12/2026 (interações de cenário e revisão final)

## 2. Decisões do projeto

| Decisão | Motivo |
|---|---|
| Base de tradução: **espanhol** (e não inglês) | O espanhol permite adaptação mais fluida e melhor ajuste do texto nos balões de diálogo, evitando cortes (overflow) |
| Tradução nas planilhas CSV, não direto no JSON | Permite revisar, buscar e corrigir em massa sem risco de quebrar a estrutura do jogo |
| Texto final em **MAIÚSCULAS e sem acentos** | A fonte nativa do Construct 3 não renderiza acentos e minúsculas corretamente; a conversão é automática na exportação |
| Patch por substituição do idioma espanhol | O jogo não tem opção de PT-BR; o jogador deixa o idioma em espanhol e vê o texto em PT-BR no lugar |

## 3. Ferramentas utilizadas

- **Python 3** — scripts de extração e exportação
- **pandas** — leitura e processamento das planilhas CSV
- **Git e GitHub** — versionamento e publicação do projeto
- **Google Sheets** — planilha de controle da tradução
- **Epic Games Store** — origem do jogo (distribuído gratuitamente)
- **Muse (Chiclete), assistente de IA** — tradução das interações de cenário, revisão de consistência e verificação automatizada (10/12/2026)

## 4. Passo a passo

### 4.1 Extração

Os scripts `import json.py` (diálogos) e `importar_data.py` (sistema) varrem os arquivos JSON originais do jogo e extraem todos os textos para as planilhas:

- `TRABALHO_BASE_ESPANHOL.csv` — 4.392 linhas de diálogos, com as colunas `File_ID` (posição exata do texto no JSON), `Texto_Espanhol` e `Traducao_PTBR`
- `TRABALHO_DATA.csv` — 79.218 linhas extraídas de `data.json` e `data_fix.json`, com `File_ID`, `Texto_Original_ES` e `Traducao_PTBR`

Atenção: a maior parte das 79.218 linhas do `TRABALHO_DATA.csv` **não é texto traduzível** — são nomes de objetos, animações, caminhos de imagem e referências internas do motor. Traduzir essas linhas quebraria o jogo. O texto exibido de verdade vive nos arrays de idioma do `data.json`, onde cada fala aparece em 4 versões (italiano, inglês, francês e espanhol).

### 4.2 Tradução dos diálogos (dezembro de 2025)

- 4.392 linhas traduzidas do espanhol para o PT-BR
- Gírias e tom dos personagens adaptados para o português brasileiro (ex.: o orangotango Bandar fala de forma truncada; a fala dele foi mantida com esse registro)
- Nomes próprios mantidos: Lila, Kaan, Bandar, Hinon, Podla, Lomri
- Exportação conferida nos arquivos `Translation/dlg_choose_es.json` e `Translation/dlg_dialoghi_es.json`

### 4.3 Tradução das interações de cenário (10/12/2026)

- Das 79.218 linhas do `TRABALHO_DATA.csv`, foram identificadas **31 falas únicas** em espanhol que são texto exibido de verdade (pensamentos da protagonista, descrições de objetos, placas e avisos)
- Traduzidas e preenchidas em **80 ocorrências** (cada fala aparece em mais de um lugar do jogo, nos dois arquivos `data.json` e `data_fix.json`)
- Traduzidos **somente os textos em espanhol** (posição `[3][3]` dos arrays de idioma) — os textos em italiano, inglês e francês foram mantidos, e nenhum nome interno do jogo foi alterado
- Exemplos: "Estas plantas parecen imparables, ¡crecen por todas partes!" → "Essas plantas parecem imparáveis, crescem por toda parte!"; "«Cerrado. Abrimos por la tarde. ¡O cuando me apetezca!» - Hinon" → "«Fechado. Abrimos à tarde. Ou quando me der na telha!» - Hinon"

### 4.4 Exportação

O `ATUALIZAR_GAME.bat` executa os dois scripts de exportação de uma só vez:

- `exportar_limpo.py` — lê `TRABALHO_BASE_ESPANHOL.csv` e injeta as traduções em `Translation/dlg_choose_es.json` e `Translation/dlg_dialoghi_es.json`, convertendo tudo para maiúsculas sem acento
- `exportar_data.py` — lê `TRABALHO_DATA.csv` e injeta as traduções em `Translation/data.json` e `Translation/data_fix.json`, com a mesma conversão
- `exportar_json.py` — variante que exporta com acentos, usada só para conferência

Pré-requisito: os arquivos `data.json` e `data_fix.json` **originais do jogo** precisam estar na pasta `Translation/` antes de rodar o `ATUALIZAR_GAME.bat`. Eles não estão no repositório porque são arquivos proprietários do jogo.

### 4.5 Revisão e QC (10/12/2026)

Verificação automatizada sobre as 4.392 linhas de diálogos:

| Checagem | Resultado |
|---|---|
| Linhas sem tradução | 0 |
| Restos de espanhol (¿ / ¡) | 0 |
| Marcadores de pendência (TODO, ???) | 0 (os 4 achados eram a palavra "TODOS") |
| Mesma fala em espanhol com traduções diferentes | 2 — padronizadas |
| Falas bem mais longas que o original (risco de estourar o balão) | 50 encontradas, 29 encurtadas |
| Tags de formatação `[font=...]` divergentes | 997 linhas perderam o negrito na tradução (ver "Pendências") |

Revisão contextual por amostragem (35 falas lidas em espanhol e PT-BR) encontrou 3 erros de sentido, todos corrigidos:

- "¿Te gusta la podla?" estava como "você gosta de podar?" — *podla* é a planta, não o verbo podar → "você gosta de podla?"
- "adorador de dioses" estava como "adorador de Deus" — o jogo tem vários deuses → "adorador de deuses"
- "Todo." estava como "Todos." — não há pessoas como referente → "Tudo."

E 1 correção de consistência de personagem:

- Hinon (dono da Casa de Chá) estava no feminino em 4 linhas e no masculino nas demais. O original espanhol diz "el propietario y único trabajador" e outras falas usam "ele" e "deixá-lo" — padronizado para o masculino. **A confirmar jogando.**

Total: **45 correções aplicadas** (16 de sentido/consistência e 29 encurtamentos). A lista completa está em `revisao-universe-for-sale.md`.

### 4.6 Launcher (versão final para os jogadores)

O patch em si (planilhas, scripts, JSONs) é o material de trabalho do projeto. A versão final para o público é o **`launcher.py`** — uma janela gráfica em Python (Tkinter, só biblioteca padrão) que faz tudo sozinha:

1. O jogador escolhe a pasta do jogo instalado (botão **Procurar** com seletor de pasta, ou **Detectar automaticamente** que procura nos caminhos comuns da Steam, Epic e Heroic no Windows e no Linux).
2. O launcher encontra os 4 arquivos do patch (`dlg_choose_es.json`, `dlg_dialoghi_es.json`, `data.json`, `data_fix.json`) dentro da pasta, mesmo que estejam em subpastas.
3. Faz backup dos originais em `backup-traducao-ptbr-<data-hora>/` dentro da pasta do jogo.
4. Copia os `data.json`/`data_fix.json` originais para `Translation/` e roda `exportar_limpo.py` e `exportar_data.py` para gerar os arquivos traduzidos. O sucesso da exportação é confirmado pela saída dos scripts (os scripts saem com código 0 mesmo quando falham — o launcher verifica o "✅" na saída).
5. Copia os 4 arquivos traduzidos para os lugares originais.
6. Mostra os créditos, a descrição do projeto e o agradecimento. Tem botão de **Restaurar backup** (volta os originais) e de doação via Pix (opcional).

Requisitos do jogador: o jogo instalado e Python 3. O jogo já foi distribuído de graça na Epic Games; o projeto não verifica a origem da cópia — só pede que, se possível, o jogador apoie os desenvolvedores. O launcher foi testado em 10/12/2026 com uma pasta de jogo simulada: aplicar, gerar o patch e restaurar o backup funcionaram, e os testes pegaram 2 bugs reais (o backup sendo confundido com arquivo do jogo na restauração e a exportação falhando em silêncio) que foram corrigidos antes da entrega.

### 4.7 Doações

O projeto é gratuito e sem fins lucrativos. Doações via Pix são opcionais e só para quem quiser ajudar o tradutor. A chave Pix ainda não foi definida (a definir pelo mantenedor).

## 5. Checklist do projeto

- [x] Extração dos diálogos
- [x] Extração dos arquivos de sistema
- [x] Tradução dos diálogos (4.392 linhas)
- [x] Tradução das interações de cenário (31 falas)
- [x] Scripts de exportação funcionando
- [x] Revisão e QC (10/12/2026)
- [ ] Gerar o patch (`data.json` / `data_fix.json` traduzidos)
- [ ] Testar o jogo do início ao fim com o patch
- [ ] Decidir sobre o negrito perdido (997 linhas)
- [ ] Publicar a versão final no GitHub (release)

## 6. Pendências conhecidas

1. **Negrito perdido em 997 linhas.** O original marca palavras em destaque com `[font=Bold]...[/font]` e a tradução removeu essas marcas. O jogo funciona normalmente, só perde o destaque visual. Restaurar tudo de forma automática é arriscado porque as frases mudaram de ordem na tradução; o ideal é uma passada manual, fala por fala.
2. **Gênero do Hinon.** Padronizado como homem com base no texto original. Confirmar jogando.
3. **Fala do Bandar ("humano blando" → "bola-humana").** Pode ser uma piada intencional (Hinon é redondo) ou um deslize. Confirmar jogando.
4. **Patch e teste no jogo.** Dependem dos arquivos originais do jogo e de uma sessão de teste.

## 7. Créditos

- **Liderança, tradução e ferramentas:** DouglasSVieira
- **Revisão e QC assistidos por IA:** Muse (Chiclete) — tradução das interações de cenário, revisão de consistência e verificação automatizada (10/12/2026)

A tradução dos diálogos (4.392 linhas) é trabalho autoral do tradutor. O uso de IA na revisão e nas interações de cenário está declarado aqui por transparência.
