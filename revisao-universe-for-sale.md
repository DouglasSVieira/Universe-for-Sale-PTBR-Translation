# Revisão — Tradução PT-BR: Universe for Sale

**Data:** 10/12/2026 | **Repositório:** DouglasSVieira/Universe-for-Sale-PTBR-Translation

## Resumo

- **Interações de cenário (TRABALHO_DATA.csv): traduzidas.** Eram 0 linhas com tradução; agora são **80 ocorrências preenchidas**, correspondendo a **31 falas únicas** em espanhol (pensamentos da protagonista, descrições de objetos e placas). Todo o resto do arquivo (cerca de 79 mil linhas) é nome de objeto, animação, caminho de imagem ou código do jogo — isso não se traduz, e traduzir quebraria o projeto.
- **Diálogos (TRABALHO_BASE_ESPANHOL.csv): revisados.** 4.392 linhas, nenhuma vazia. A tradução estava muito boa no geral. Apliquei **45 correções**: 16 de sentido/consistência e 29 encurtamentos para caber no balão de diálogo.
- **Nada foi enviado ao GitHub.** Os arquivos revisados estão na pasta `revisado/` para você aprovar antes.

## Tradução das interações (DATA) — as 31 falas

| Espanhol | PT-BR |
|---|---|
| Afortunadamente, la iglesia está casi vacía. Pasaremos desapercibidos. | Felizmente, a igreja está quase vazia. Vamos passar despercebidos. |
| Bonito jardín. | Jardim bonito. |
| Diría que estos objetos proceden de todo el sistema solar. | Eu diria que esses objetos vêm de todo o sistema solar. |
| Dormir suena bien, pero hoy debería intentar hacer algo. | Dormir seria bom, mas hoje eu deveria tentar fazer alguma coisa. |
| Está demasiado ocupado rezando. | Ele está ocupado demais rezando. |
| Estas plantas parecen imparables, ¡crecen por todas partes! | Essas plantas parecem imparáveis, crescem por toda parte! |
| Esto está demasiado oscuro. Podría perderme. | Está escuro demais aqui. Posso me perder. |
| Estos lomris están por todas partes... | Estes lomris estão por toda parte... |
| Ha empezado a llover. | Começou a chover. |
| Me resulta curioso ver una catedral por aquí. | Acho curioso ver uma catedral por aqui. |
| Menudas vistas. | Que vista! |
| Menudas vistas. Aunque será mejor no mirar hacia abajo. | Que vista! Embora seja melhor não olhar para baixo. |
| Mmmm, igual no debería salir en pijama. | Hmm, acho que não deveria sair de pijama. |
| No es buena idea estar fuera con este tiempo. | Não é uma boa ideia ficar lá fora com esse tempo. |
| No hay nadie en la celda. | Não há ninguém na cela. |
| No parece muy estable. | Não parece muito estável. |
| Parece que el cableado empieza aquí. | Parece que a fiação começa aqui. |
| Parece un poco borde. | Parece meio grosseiro. |
| Podría echar un vistazo en lo que espero a Lila. | Posso dar uma olhada enquanto espero a Lila. |
| Qué caras tan benévolas. | Que rostos tão benevolentes. |
| Será mejor que no los moleste. | É melhor não incomodá-los. |
| Un daruma. Qué mono. | Um daruma. Que fofo. |
| Un orangután sabio. | Um orangotango sábio. |
| ¡Cuántas pantallas para un salón de té! ¿No es un poco excesivo? | Quantas telas para um salão de chá! Não é um pouco exagerado? |
| «Baja la voz para no perturbar la meditación». | «Fale baixo para não perturbar a meditação». |
| «Cerrado. Abrimos por la tarde. ¡O cuando me apetezca!» - Hinon | «Fechado. Abrimos à tarde. Ou quando me der na telha!» - Hinon |
| «Se busca orangután con buena actitud para capturar fauna local». | «Procura-se orangotango com boa atitude para capturar a fauna local». |
| «¡Bayas podla! ¡Buenas para el estómago y para el espíritu!» | «Bagas podla! Boas para o estômago e para o espírito!» |
| ¿Cubos de basura? ¿Dónde estoy? | Latas de lixo? Onde estou? |
| ¿La iglesia cuenta con una instalación hidropónica privada? | A igreja tem uma instalação hidropônica particular? |
| ¿Qué hora es? Parece muy tarde. | Que horas são? Parece muito tarde. |

Detalhe técnico: traduzi só os textos em espanhol (o jogo carrega o idioma espanhol e mostra o PT-BR no lugar, igual aos diálogos). As versões em italiano, inglês e francês ficaram como estavam, e os nomes internos do jogo não foram tocados.

## Correções nos diálogos — sentido e consistência (16)

| Linha | Espanhol | Antes | Depois | Motivo |
|---|---|---|---|---|
| 608 | Encantado. | Prazer em conhecê-lo. | Encantado. | Padronizar "Encantado." (mesma fala em outra cena usa "Encantado.") |
| 1280 | Tenemos toda clase de tés e infusiones; incluidos los más inusuales de toda la colonia. ¡Y todos los prepara [font=Bold]un servidor[/font]! Tome, ¡aquí tiene la carta con los favoritos de nuestros clientes! | E eu mesma preparo todos! | E eu mesmo preparo todos! | Hinon é homem (ES "el propietario"; "deixá-lo"/"ele" em outras falas) — padronizar com a linha 1238 |
| 1588 | Tenemos toda clase de tés e infusiones; incluidos los más inusuales de toda la colonia. ¡Y todos los prepara [font=Bold]un servidor[/font]! Tome, ¡aquí tiene la carta con los favoritos de nuestros clientes! | E eu mesma preparo todos! | E eu mesmo preparo todos! | Hinon é homem — padronizar com a linha 1238 |
| 1556 | ¿Eh? ¿Eh? En fin, soy Hinon, ¡el propietario y único trabajador del salón de té de Hinon! | a dona e única funcionária | o dono e único funcionário | Hinon é homem (ES "el propietario y único trabajador") |
| 2250 | ¡No digas tonterías! Puede que Tomoto sea un despreciable ser humano, pero no es un adorador de dioses descerebrado. | adorador de Deus sem cérebro | adorador de deuses sem cérebro | "dioses" é plural — o jogo tem vários deuses (Igreja dos Muitos Deuses) |
| 2875 | Todo. | Todos. | Tudo. | "Todo." = tudo, não "todos" (não há pessoas como referente) |
| 2878 | En fin, ¿te gusta la podla? | você gosta de podar? | você gosta de podla? | "podla" é substantivo (a planta/fruta), não o verbo podar |
| 1191 | ¡En el [font=Bold]salón de té de Hinon[/font] no negamos refugio a los [font=Bold]rezagados[/font]! | No Hinon Tea Room, não negamos abrigo | Na Casa de Chá Hinon, não negamos abrigo | "Tea Room" ficou em inglês |
| 2105 | Acaba de [font=Bold]reservar[/font] una [font=Bold]mesa[/font] para verse conmigo en el salón de Hinon... | no lounge do Hinon | na casa de chá do Hinon | "lounge" em inglês; padronizar com "Casa de Chá Hinon" |
| 2014 | Hinon... [font=Bold]¡Que no lo sé, leñe![/font] | Não sei, leñe! | Não sei, droga! | "leñe" ficou em espanhol (interjeição) |
| 726 | ¿TÚ SABER? NOS EMPEZAR COMO ESCLAVOS. ESO PENSAR ELLOS. | Tudo comecou como um tipo de escravidao. Era isso que eles pensavam. | Nós começamos como escravos. É isso que eles pensam. | "NOS EMPEZAR COMO ESCLAVOS" = nós começamos como escravos (também faltavam acentos) |
| 2626 | Solo yo y Hinon. Lila hablar con nos solo. Nos casi familia. | Só eu e a Hinon. | Só eu e o Hinon. | Hinon é homem |
| 460 | Bien, porque no te lo daría ni muerto. | nem se estivesse [font=Bold]morto[/font]. | nem se estivesse morto. | tag [font=Bold] adicionada sem existir no original |
| 1208 | Es el primero que veo, la verdad. | Para ser sincera, é a primeira vez que vejo uma. | É o primeiro que vejo, pra falar a verdade. | ES diz "el primero" (masculino, refere-se a algo); a versão anterior inventava gênero feminino |
| 2737 | ALGUIEN DISTINTO A LA CLIENTELA HABITUAL DEL MERCADO... Y A HINON, OBVIAMENTE. | ALGUÉM DIFERENTE DA CLIENTELA HABITUAL DO MERCADO... E DA HINON, OBVIAMENTE. | ALGUÉM DIFERENTE DA CLIENTELA HABITUAL DO MERCADO... E DO HINON, OBVIAMENTE. | Hinon é homem |
| 2738 | ALGUIEN DISTINTO A LA CLIENTELA HABITUAL DEL MERCADO... Y A HINON, OBVIAMENTE. | ALGUÉM DIFERENTE DA CLIENTELA HABITUAL DO MERCADO... E DA HINON, OBVIAMENTE. | ALGUÉM DIFERENTE DA CLIENTELA HABITUAL DO MERCADO... E DO HINON, OBVIAMENTE. | Hinon é homem |

## Correções nos diálogos — encurtamentos (29)

Frases que estavam bem mais longas que o original e podiam estourar o balão de diálogo. Mesmo sentido, menos palavras.

| Linha | Espanhol | Antes | Depois |
|---|---|---|---|
| 94 | ¿Qué pasa? | O que está acontecendo? | O que houve? |
| 214 | Dejémoslo aquí. | Vamos deixar por isso mesmo. | Vamos deixar assim. |
| 254 | Te buscarán. | Eles virão procurar por você. | Eles vão te procurar. |
| 509 | A unos 130 kilómetros aquí. | Aproximadamente a 130 quilômetros daqui. | A uns 130 quilômetros daqui. |
| 1249 | No lo dudo. | Não tenho dúvidas disso. | Não duvido. |
| 1457 | Gracias, muy amable. | Muito obrigado, isso é muita gentileza da sua parte. | Muito obrigado, que gentileza. |
| 1505 | ¿No te apetece ir? | Você não está com vontade de ir? | Não está a fim de ir? |
| 1524 | Eso parece, sí. | Parece ser esse o caso, sim. | Parece que sim. |
| 1603 | Un momento, tengo vértigo. | Espere um minuto, estou me sentindo tonto. | Espera, estou tonto. |
| 1740 | Eso parece, sí. | Parece ser esse o caso, sim. | Parece que sim. |
| 1881 | Suelen decirme que es fácil hablar conmigo. | As pessoas costumam me dizer que sou uma pessoa com quem é fácil conversar. | Dizem que é fácil falar comigo. |
| 2038 | ¿Hice algo ayer que te enfadase? | Fiz alguma coisa ontem que te deixou com raiva? | Fiz algo ontem que te irritou? |
| 2191 | Es una forma de verlo. | Essa é uma maneira de ver as coisas. | É um jeito de ver. |
| 2192 | Es una forma de verlo. | Essa é uma maneira de ver as coisas. | É um jeito de ver. |
| 2193 | Es una forma de verlo. | Essa é uma maneira de ver as coisas. | É um jeito de ver. |
| 2312 | No estoy seguro de entenderte. No busco nada. | Não tenho certeza se te entendi. Não estou procurando nada em específico. | Não sei se entendi. Não procuro nada. |
| 2465 | Digamos que te creo. | Digamos apenas que eu acredito em você. | Digamos que eu acredito em você. |
| 2636 | Cierto, pero no lo decía por eso. | É verdade, mas não era isso que eu queria dizer. | É verdade, mas não era por isso. |
| 2915 | [font=Bold]¡Lila, basta![/font]No sé qué te pasa. | [font=Bold]Lila, pare com isso![/font] Eu não sei o que há de errado com você. | [font=Bold]Lila, para![/font] Não sei o que há com você. |
| 2920 | Sí, solía beberla a menudo. | Sim, eu costumava beber isso com frequência. | Sim, eu bebia isso sempre. |
| 2921 | Sí, solía beberla a menudo. | Sim, eu costumava beber isso com frequência. | Sim, eu bebia isso sempre. |
| 2922 | Sí, solía beberla a menudo. | Sim, eu costumava beber isso com frequência. | Sim, eu bebia isso sempre. |
| 2954 | ¿Tiene que ver con lo de anoche? | Tem alguma relação com o que aconteceu ontem à noite? | Tem a ver com ontem à noite? |
| 2956 | ¿Dije algo malo en el mercado? | Será que eu disse alguma coisa errada no mercado? | Eu disse algo errado no mercado? |
| 3095 | No me refería a eso. | Não era isso que eu queria dizer. | Não foi isso que eu quis dizer. |
| 3815 | Ya has oído. | Você já ouviu isso antes. | Você já ouviu. |
| 3901 | Solo déjate ir. Vuelve al ahora. | Simplesmente deixe ir. Retorne ao momento presente. | Só se deixe levar. Volte ao agora. |
| 4066 | Digamos que te creo y vamos a mi casa. | Digamos que eu acredite em você e iremos para minha casa. | Digamos que eu acredito em você e vamos pra minha casa. |
| 4291 | Perdón por lo de antes. | Desculpe pelo ocorrido anteriormente. | Desculpe por antes. |

## Achados da revisão (não alterei — precisam da sua decisão)


1. **Negrito perdido em 997 linhas.** O original marca palavras em destaque com `[font=Bold]...[/font]` e a tradução tirou essas marcas em 997 falas. O jogo funciona normal sem elas, só perde o destaque visual (ex.: o nome KAAN, a palavra "gato" e os gritos). Restaurar tudo de forma automática é arriscado porque as frases mudaram de ordem; dá para fazer numa segunda passada, com calma, ou deixar assim.
2. **Hinon é homem — confirar no jogo.** O original em espanhol diz "el propietario y único trabajador" e outros textos tratam Hinon no masculino ("deixá-lo", "ele"). Padronizei tudo para o masculino ("o dono", "eu mesmo preparo"). Se no jogo ele for mulher, é só avisar que eu reverto 4 linhas.
3. **Bandar: "humano blando" virou "bola-humana".** A fala do Bandar diz que ele ajuda o "humano mole" Hinon; a tradução colocou "bola-humana". Pode ser uma piada intencional (Hinon é redondo), então deixei como estava — vale conferir no jogo.
4. **"Creía que no te interesaba unirte al culto"** ficou "interessado" (masculino). Não dá para saber pelo texto se quem ouve é o Mestre ou a Lila — deixei como estava.
5. **Falsos alarmes descartados:** nenhum "TODO" ou "???" de verdade (era a palavra "TODOS"); nenhuma fala sem tradução; nenhum resto de espanhol (¿/¡) nos diálogos.

## O que falta para finalizar


1. **Criar o patch dos dados (`data.json` / `data_fix.json`).** Esses arquivos originais do jogo não estão no repositório (e nem podem estar — são arquivos do jogo). No seu PC, coloque os dois CSVs revisados na pasta do projeto, copie o `data.json` e o `data_fix.json` originais do jogo para a pasta `Translation/` e rode o `ATUALIZAR_GAME.bat`. Ele injeta as traduções e gera os arquivos prontos.
2. **Testar no jogo.** Jogue o começo com o idioma em espanhol e veja se os balões aparecem em PT-BR, se nada estoura a tela e se as interações (pensamentos, placas, objetos) aparecem traduzidas.
3. **Subir ao GitHub.** Quando você aprovar, eu subo os dois CSVs revisados (e atualizo o README com o novo status) ou você sobe direto daí.
