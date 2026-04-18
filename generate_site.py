from pathlib import Path
import json, textwrap, zipfile

base = Path('/mnt/data/museu_html_site')
assets_css = base/'assets'/'css'
assets_js = base/'assets'/'js'
alas_dir = base/'alas'
reliquias_dir = base/'reliquias'

rooms = [
  {
    'slug':'kaun','name':'Kaun','subtitle':'Peças em circulação',
    'lead':'Objetos que ainda trocam de mão em portos, arsenais, mercados negros e camarotes de navio.',
    'note':'Nesta ala, o valor da peça convive com o rumor de uso recente. Nada aqui parece intocado.',
    'wall':'wall-kaun'
  },
  {
    'slug':'elytas','name':'Elytas','subtitle':'Peças únicas',
    'lead':'Objetos cercados por herança, guerra, favor, chantagem e nomes que o mar ainda não esqueceu.',
    'note':'Cada peça aqui merece distância própria. O visitante entra como quem atravessa coleção privada demais para estar aberta.',
    'wall':'wall-elytas'
  },
  {
    'slug':'myst','name':'Myst','subtitle':'Lendas com marca',
    'lead':'Relíquias que deixam prova no corpo do portador. O acervo aqui já não parece apenas raro; parece ofensivo à escala humana.',
    'note':'A madeira escurece, o metal esfria e a sala ganha mais silêncio do que texto.',
    'wall':'wall-myst'
  },
  {
    'slug':'cataclysm','name':'Cataclysm','subtitle':'Anomalias absolutas',
    'lead':'Entradas de acesso controlado. O museu registra a existência dessas peças sem a pretensão de domesticá-las.',
    'note':'Aqui o vazio faz parte da museografia. O que não é mostrado pesa tanto quanto o que está na vitrine.',
    'wall':'wall-cataclysm'
  },
]

relics = [
{"code":"K-01","slug":"investida-do-dragao","name":"Investida do Dragão","room":"kaun","rarity":"Kaun","object":"Punhos do Primeiro Rugido","objectDetail":"um par de munhequeiras de bronze rachado","field":"Combate e guerra","circulation":"4 cópias conhecidas","phenomenon":"Desperta uma lembrança física impossível, como se o portador tivesse sobrevivido a cem duelos que nunca viveu.","signal":"As juntas estalam como madeira sob pressão, e o som do primeiro golpe chega com eco baixo, quase de trovão.","trigger":"Desafio","effect":"Enxurrada Zero: faça um ataque livre com cada arma equipada. Se tiver só uma arma, esse ataque causa 20 de dano adicional.","cost":"Sem efeito corporal conhecido.","rumor":"Duas cópias estão em posse da Organização.","publicText":"Peça de choque frontal, respeitada por marinheiros, soldados e duelistas que reconhecem nela uma violência antiga.","archive":"Usuários frequentes juram que o objeto reconhece cheiro de guerra e pesa mais quando a luta é covarde.","glyph":"◌"},
{"code":"K-02","slug":"manto-das-mares","name":"Manto das Mares","room":"kaun","rarity":"Kaun","object":"Fivela de Água Funda","objectDetail":"fecho de cinto feito de coral escuro e aço naval","field":"Mar e água","circulation":"3 cópias conhecidas","phenomenon":"Convoca uma película de pressão marítima tão fina que quase ninguém a vê; o golpe é desmanchado antes da quebra.","signal":"Cheiro de sal, umidade no ar e gotas surgindo onde não havia água um instante antes.","trigger":"Compaixão","effect":"Escudo Zero: até o início do próximo turno, todo dano sofrido pelo usuário e por cada aliado presente é reduzido à metade.","cost":"Sem efeito corporal conhecido.","rumor":"Uma cópia circula no mercado negro do Imenso Mar.","publicText":"Relíquia de proteção marítima cuja fama corre em navios de escolta, clínicas de porto e contrabando discreto.","archive":"A roupa do portador sempre termina a cena mais úmida do que deveria.","glyph":"≈"},
{"code":"K-03","slug":"sopro-do-zefiro","name":"Sopro do Zéfiro","room":"kaun","rarity":"Kaun","object":"Pêndulo das Correntes Altas","objectDetail":"pingente de osso branco preso por fio azul","field":"Elementos e natureza","circulation":"5 cópias","phenomenon":"O portador não solta vento: muda a pressão ao redor do próprio corpo e deixa que o ar complete o resto.","signal":"Cartas, cinza, cabelos e papel se inclinam na direção errada.","trigger":"Sinergia","effect":"Elementos Zero: todo dano causado pelo usuário se torna ar ou raio, ignora afinidades defensivas, recebe +5 e dura até o fim da cena.","cost":"Sem efeito corporal conhecido.","rumor":"Ferreiros do mercado negro a reproduzem com frequência.","publicText":"Uma das peças mais vistas no circuito clandestino, sempre associada a velocidade limpa e mudança súbita de ritmo.","archive":"Quem usa o objeto demais costuma sentir frio em dias quentes.","glyph":"✦"},
{"code":"K-04","slug":"garra-do-veterano","name":"Garra do Veterano","room":"kaun","rarity":"Kaun","object":"Medalha Sem Retiro","objectDetail":"medalha militar mordida e presa a um couro gasto","field":"Combate e guerra","circulation":"3 cópias registradas","phenomenon":"Corta a distância entre o soldado que o portador é e o monstro de sobrevivência que ele precisaria ser para voltar inteiro.","signal":"A respiração desacelera em vez de acelerar. A dor continua ali, mas deixa de mandar no corpo.","trigger":"Vingança","effect":"Limites Zero: até o fim da cena, o dado de todos os atributos sobe um passo, até o máximo de d12. O usuário recebe uma ação adicional.","cost":"Sem efeito corporal conhecido.","rumor":"Uma cópia foi confiscada por um Almirante como troféu de guerra.","publicText":"Objeto de campanha e resistência extrema, lembrado por retornos improváveis e batalhas que deveriam ter acabado antes.","archive":"Veteranos dizem que o perigo do objeto é lembrar ao usuário o quanto ele ainda consegue aguentar.","glyph":"✢"},
{"code":"K-05","slug":"bencao-da-raposa","name":"Bênção da Raposa","room":"kaun","rarity":"Kaun","object":"Argola da Nona Raposa","objectDetail":"anel fino de cobre enegrecido","field":"Mente e ilusão","circulation":"2 cópias","phenomenon":"Não acelera o usuário. Desacelera o resto do mundo na cabeça dele. Padrões se revelam e hesitações viram mapa.","signal":"O olhar do portador para de correr pelo campo e passa a ler o atraso dos outros.","trigger":"Estratégia","effect":"Triângulo Zero: o usuário e até dois aliados visíveis fazem imediatamente um ataque livre com +5 em Precisão.","cost":"Sem efeito corporal conhecido.","rumor":"É disputada por estrategistas, mercenários e chefes de caça.","publicText":"Peça de leitura de campo, valorizada por quem prefere antecipação a força bruta.","archive":"Usuários mais antigos desenvolvem o hábito irritante de terminar a frase dos outros.","glyph":"◍"},
{"code":"K-06","slug":"aura-do-carvao-ardente","name":"Aura do Carvão Ardente","room":"kaun","rarity":"Kaun","object":"Bracelete de Escória Viva","objectDetail":"aro de ferro vulcânico que nunca esfria por completo","field":"Elementos e natureza","circulation":"4 cópias","phenomenon":"O calor reorganiza o ar ao redor do portador e força o cenário a reconhecer fogo, peso e terra.","signal":"Metal aquece antes do toque, água evapora em película fina e a marca se torna desconfortável até para o dono.","trigger":"Desafio","effect":"Elementos Zero: todo dano causado se torna fogo ou terra, ignora afinidades defensivas, causa +5 e dura até o fim da cena.","cost":"Sem efeito corporal conhecido.","rumor":"É comum entre piratas que operam em rotas vulcânicas.","publicText":"Objeto de presença térmica severa, reconhecido pelo desconforto que causa antes mesmo de ser ativado.","archive":"Portadores de longo uso relatam dificuldade de sentir frio logo após uma cena intensa.","glyph":"✷"},
{"code":"K-07","slug":"toque-da-sepultura","name":"Toque da Sepultura","room":"kaun","rarity":"Kaun","object":"Rosário do Último Vigia","objectDetail":"cordão de contas ósseas com uma peça quebrada","field":"Trevas e morte","circulation":"2 cópias","phenomenon":"Convoca o tipo de presença que não entra na sala, mas já estava esperando ali. Em vez de ferir, estabiliza.","signal":"O som ambiente perde corpo por um instante. Quem está próximo sente a pele arrepiar sem vento algum.","trigger":"Compaixão","effect":"Tônico Zero: o usuário e qualquer número de aliados visíveis recuperam PV e se recuperam de todas as condições.","cost":"Sem efeito corporal conhecido.","rumor":"Ambas as cópias surgem em histórias ligadas a funerais clandestinos do Imenso Mar.","publicText":"Peça de cura severa e inquietante, reverenciada e evitada na mesma medida.","archive":"Alguns portadores evitam dormir com o objeto no quarto.","glyph":"†"},
{"code":"K-08","slug":"corrente-do-primata","name":"Corrente do Primata","room":"kaun","rarity":"Kaun","object":"Corrente de Punho Livre","objectDetail":"elo curto enrolado no punho como se fosse pulseira","field":"Combate e guerra","circulation":"3 cópias","phenomenon":"Desorganiza a lógica do combate. O usuário não fica elegante; fica impossível de ler.","signal":"O primeiro passo já vem fora do ritmo esperado. Aliados próximos sentem impulso de avançar juntos.","trigger":"Sequência","effect":"Enxurrada Zero: faça um ataque livre com cada arma equipada. Se tiver só uma arma, esse ataque causa 20 de dano adicional.","cost":"Sem efeito corporal conhecido.","rumor":"Caçadores de recompensa e assassinos pagam fortunas por uma.","publicText":"Relíquia de timing brutal, mais associada a emboscada do que a duelo limpo.","archive":"O risco do objeto é comportamental: ele recompensa agressão e ritmo, não prudência.","glyph":"⛓"},
{"code":"E-01","slug":"flagelo-do-mar-profundo","name":"Flagelo do Mar Profundo","room":"elytas","rarity":"Elytas","object":"Sino de Pressão Negra","objectDetail":"sino náutico sem badalo, forjado em metal frio","field":"Mar e água / Trevas","circulation":"Único no mundo","phenomenon":"É a pressão das profundezas trazida para cima. O objeto não afoga: esmaga.","signal":"Líquidos gelam, luzes parecem mais fracas e o ar fica pesado o bastante para ser notado pela pele.","trigger":"Vingança","effect":"Flagelo Zero: escolha qualquer quantidade de criaturas visíveis. Cada uma sofre dano de gelo e fica lenta e fraca.","cost":"Sem efeito corporal fixo.","rumor":"Última localização conhecida: nas mãos de um capitão pirata desaparecido ao norte.","publicText":"Peça única, lembrada por relatos em que a sala parecia menor e o mundo prendia o fôlego.","archive":"Toda vez que desperta, a cena assume uma compressão que ninguém esquece direito.","glyph":"◐"},
{"code":"E-02","slug":"visao-do-oraculo","name":"Visão do Oráculo","room":"elytas","rarity":"Elytas","object":"Luneta das Horas Mortas","objectDetail":"pequena luneta de latão com lente rachada por dentro","field":"Mente e ilusão","circulation":"Único no mundo","phenomenon":"Não prevê o futuro; corta o atraso entre percepção e decisão.","signal":"O portador fica calmo demais. Não reage ao perigo; simplesmente se move como se ele já tivesse acontecido.","trigger":"Estratégia","effect":"Limites Zero ampliado: até o fim da cena, todos os atributos sobem um passo até d12. O usuário ganha uma ação adicional neste turno e nos seguintes.","cost":"O custo real é psicológico: muita gente que a usa começa a odiar surpresas.","rumor":"Dizem que um dos Almirantes tentou obtê-la e falhou.","publicText":"Objeto de precisão cognitiva extrema, tratado como peça de coleção antes mesmo de ser arma.","archive":"A relíquia torna o imprevisível pessoalmente intolerável.","glyph":"◉"},
{"code":"E-03","slug":"despertar-da-fenix","name":"Despertar da Fênix","room":"elytas","rarity":"Elytas","object":"Broche da Brasa Clara","objectDetail":"joia de metal dourado escurecido em formato de asa","field":"Cura e suporte","circulation":"Único no mundo","phenomenon":"As chamas deste objeto não consomem. Elas reconstroem.","signal":"Luz dourada sem fonte visível, calor suave e cheiro de tecido aquecido ao sol.","trigger":"Amor","effect":"Tônico Zero ampliado: o usuário e aliados visíveis recuperam PV, removem condições e recebem cura adicional.","cost":"Sem efeito corporal fixo.","rumor":"Diversas histórias de cura impossível no Imenso Mar provavelmente se referem a este objeto.","publicText":"Milagre portátil com reputação perigosa, cercado por histórias de recuperação impossível.","archive":"Há quem se recuse a ver esse fogo duas vezes.","glyph":"✶"},
{"code":"E-04","slug":"danca-do-espectro","name":"Dança do Espectro","room":"elytas","rarity":"Elytas","object":"Espelho Partido do Convés","objectDetail":"amuleto de espelho quebrado que reflete o usuário ligeiramente errado","field":"Mente e ilusão / Trevas","circulation":"Único no mundo","phenomenon":"Fragmenta a presença do usuário no espaço. Não é teleporte. Não é só ilusão. É mentira perfeita demais.","signal":"Reflexos atrasam meio instante, sombras ficam mal alinhadas e o primeiro ataque inimigo perde o timing.","trigger":"Desafio","effect":"Aposta Zero ampliado: o usuário se recupera de todas as condições antes de aplicar o efeito correspondente ao resultado.","cost":"Sem efeito corporal fixo.","rumor":"Todo dono anterior desapareceu sem deixar uma morte confirmada.","publicText":"Peça de presença impossível, mais lembrada pela inquietação que deixa do que pela explicação que oferece.","archive":"O desconforto está em ver o próprio reflexo e não confiar totalmente nele.","glyph":"◇"},
{"code":"E-05","slug":"instinto-do-lobo-solitario","name":"Instinto do Lobo Solitário","room":"elytas","rarity":"Elytas","object":"Faca Sem Cabo","objectDetail":"lâmina curta que exige ser segurada com a mão nua","field":"Combate e guerra","circulation":"Único no mundo","phenomenon":"Apaga hesitação. O portador entra num estado de caça absoluta em que o alvo importa mais do que o próprio conforto.","signal":"Aliados próximos sentem uma pressão no ar, como se o corpo fosse convidado a avançar antes da cabeça concordar.","trigger":"Sequência","effect":"Triângulo Zero ampliado: o usuário e até dois aliados visíveis fazem um ataque livre com bônus de Precisão e dano adicional.","cost":"O preço está na intimidade brutal que o objeto exige: não há empunhadura entre a carne e a lâmina.","rumor":"Circula de mão em mão como se escolhesse caçadas, não donos.","publicText":"Relíquia de compromisso físico extremo, conhecida por exigir proximidade literal entre carne e violência.","archive":"A peça exige nudez da mão como parte do pacto de uso.","glyph":"⟡"},
{"code":"M-01","slug":"catarata-do-mundo-afundado","name":"Catarata do Mundo Afundado","room":"myst","rarity":"Myst","object":"Garrafa Sem Fundo","objectDetail":"garrafa de vidro escuro que jamais fica vazia, mesmo no deserto","field":"Mar e água / Elementos","circulation":"Único no mundo","phenomenon":"A garrafa não contém água: contém profundidade.","signal":"Superfícies tremem antes do impacto e o som do mar parece vir de dentro do peito de todo mundo na cena.","trigger":"Vingança","effect":"Flagelo Zero: atinge qualquer número de criaturas visíveis, causa dano e impõe atordoado e lento.","cost":"Após o uso, a pele do usuário fica azulada e fria. Em usos repetidos, marcas permanentes de pressão aparecem nos braços.","rumor":"Cartógrafos juram que a rota do objeto coincide com regiões onde navios afundam sem tempestade.","publicText":"Lenda aquática de pressão desmedida, tratada como peça de calamidade contida.","archive":"Quando aberta, libera versão reduzida do próprio Cataclisma.","glyph":"◒"},
{"code":"M-02","slug":"veu-do-fim","name":"Véu do Fim","room":"myst","rarity":"Myst","object":"Máscara Sem Rosto","objectDetail":"máscara lisa, sem olhos, sem boca, sem ornamento algum","field":"Trevas e morte / Mente","circulation":"Único no mundo","phenomenon":"Não cria ilusão: projeta certeza. Cada inimigo vê a própria morte como se ela já tivesse acontecido.","signal":"As cores da cena parecem desbotar para todo mundo por um instante.","trigger":"Estratégia","effect":"Objetivo Zero ampliado: preencha 6 seções de qualquer relógio presente na cena ou imponha abalado automaticamente a todos os inimigos visíveis.","cost":"Após o uso, o usuário fica incapaz de ver cores por algumas horas.","rumor":"Quem veste a máscara não percebe diferença. Quem a enfrenta nunca esquece.","publicText":"Peça final, quase funerária, que faz a própria sala parecer menos viva.","archive":"Só o portador paga depois pelo esvaziamento das cores.","glyph":"▢"},
{"code":"M-03","slug":"graca-dos-ancestrais","name":"Graça dos Ancestrais","room":"myst","rarity":"Myst","object":"Anel de Pedra Branca","objectDetail":"anel liso que aquece quando há sofrimento próximo","field":"Cura e suporte / Sagrado","circulation":"Único no mundo","phenomenon":"O usuário se torna canal, não fonte. A luz vem de algum lugar mais antigo do que a linguagem dos homens.","signal":"A temperatura sobe sem desconforto, a luz não projeta sombra clara e mortos recentes parecem escutar alguma coisa.","trigger":"Amor","effect":"Tônico Zero máximo: cura total de PV e recuperação de todas as condições para o usuário e todos os aliados visíveis; pode reviver um aliado ao custo do PM restante.","cost":"Após reviver um aliado, o usuário perde permanentemente 5 do valor máximo de PV.","rumor":"Religiosos o chamam de bênção; coveiros preferem chamá-lo de dívida.","publicText":"Relíquia de salvação com cobrança gravada no corpo, reverenciada com medo real.","archive":"Não há recuperação desse custo.","glyph":"◎"},
{"code":"M-04","slug":"tempestade-soberana","name":"Tempestade Soberana","room":"myst","rarity":"Myst","object":"Espada Partida do Céu","objectDetail":"espada com a lâmina rachada ao meio que funciona inteira","field":"Combate e guerra / Elementos","circulation":"Único no mundo","phenomenon":"Transforma o usuário no centro de uma tempestade contida. O clima responde ao estado emocional dele, mesmo em espaços fechados.","signal":"Ar rarefeito, eletricidade rastejando em metal, vibração baixa em madeira e vidro.","trigger":"Desafio","effect":"Elementos Zero sem limite de alvos + Enxurrada Zero no mesmo turno.","cost":"Após o uso, o cabelo do usuário fica permanentemente branco. Em usos repetidos, os olhos começam a brilhar durante tempestades.","rumor":"Toda região que a espada atravessa acaba acumulando histórias de céu errado.","publicText":"Lenda atmosférica de assinatura imediata, mais próxima de acidente histórico do que de arma comum.","archive":"Batalhas em que desperta deixam o tipo de registro que o governo prefere chamar de acidente.","glyph":"⚶"},
{"code":"C-01","slug":"eter-primordial","name":"Éter Primordial","room":"cataclysm","rarity":"Cataclysm","object":"Relicário do Éter Primeiro","objectDetail":"receptáculo antigo de origem desconhecida, lacrado por selos incompatíveis entre si","field":"Todos / origem desconhecida","circulation":"Localização desconhecida","phenomenon":"Não é um poder domesticado: é o experimento original, a energia que causou o Cataclisma em forma consciente e concentrada.","signal":"Antes da ativação, o mundo hesita.","trigger":"Qualquer estopim preenche o Relógio Zero ao máximo","effect":"Todos os efeitos Zero simultaneamente, aplicados à escolha do usuário no mesmo turno.","cost":"Após cada uso, o usuário perde a memória de exatamente 24 horas da própria vida, escolhidas aleatoriamente.","rumor":"Rumores afirmam que jaz no fundo de Constance, guardado por algo que não deveria estar vivo.","publicText":"Entrada pública reduzida. O museu admite a peça sem a oferecer por inteiro.","archive":"Após o uso, o usuário fica inconsciente até o fim da cena e não pode ser acordado por nenhum meio.","glyph":"✺"},
{"code":"C-02","slug":"vazio-absoluto","name":"Vazio Absoluto","room":"cataclysm","rarity":"Cataclysm","object":"Lâmina Oca do Vazio","objectDetail":"arma fosca que não reflete luz nem sombra corretamente","field":"Trevas e morte / inexplicável","circulation":"Localização desconhecida","phenomenon":"Não é escuridão. É ausência. O Vazio apaga por instantes a existência do que toca.","signal":"A luz não some; ela falha. O som não cala; ele deixa um buraco.","trigger":"Vingança, mas o relógio enche mais rápido","effect":"Flagelo Zero sem limite de alvos: todos os alvos visíveis sofrem dano sem tipo, ignoram-se afinidades, e ficam abalados, fracos, lentos e atordoados.","cost":"Após cada uso, uma parte do corpo do usuário fica completamente insensível para sempre.","rumor":"Alguns acreditam que um dos três Conclaves o carrega consigo e continua pagando esse preço regularmente.","publicText":"Entrada pública reduzida. A forma é mostrada; a ausência fica no resto da sala.","archive":"Após o uso, o usuário perde 50% do PV máximo atual e não pode ser curado até o próximo descanso.","glyph":"∅"},
{"code":"C-03","slug":"mare-do-julgamento","name":"Maré do Julgamento","room":"cataclysm","rarity":"Cataclysm","object":"Cálice da Maré Julgadora","objectDetail":"taça ritual gravada por dentro com linhas que parecem marés","field":"Mar e água / sagrado e profano","circulation":"Localização absolutamente desconhecida","phenomenon":"É o poder que mais se aproxima do que afundou os continentes. Quando desperta, a água em qualquer forma responde.","signal":"Superfícies líquidas se inclinam em direção ao portador e a própria geografia da luta começa a aceitar que vai mudar.","trigger":"Amor; se o PJ amado morrer na cena, o efeito ativa sozinho","effect":"Tônico Zero para todos os aliados visíveis + Flagelo Zero para todos os inimigos visíveis + redescrição imediata e permanente do ambiente.","cost":"Após o uso, o usuário não consegue se aproximar de água doce por dias. Em usos repetidos, o corpo passa a desenvolver textura de escama.","rumor":"Nenhuma das três facções dos Conclaves o possui — e isso as assusta mais do que qualquer inimigo declarado.","publicText":"Entrada pública reduzida. Presença registrada sob cautela máxima.","archive":"O usuário pode redescrever o ambiente imediatamente de forma narrativa e permanente, sem custo adicional.","glyph":"⌇"},
]

# CSS files
css_files = {
'00-reset.css': '''
*{box-sizing:border-box}html,body{margin:0;padding:0}img{max-width:100%;display:block}button,input{font:inherit}
a{text-decoration:none;color:inherit}
''',
'01-tokens.css': '''
:root{--bg:#0d0c0b;--panel:#15110e;--panel-2:#201811;--text:#f4e8d4;--muted:#d8c7ae;--accent:#b99668;--line:rgba(138,93,55,.28);--gold:rgba(195,154,104,.18);--shadow:0 24px 70px rgba(0,0,0,.28);--radius-lg:20px;--radius-md:14px;--radius-sm:10px;--max:1440px;--serif: Georgia, "Times New Roman", serif;--sans: Inter, system-ui, Arial, sans-serif}
''',
'02-base.css': '''
body{background:radial-gradient(circle at top,rgba(119,79,47,.18),transparent 24%),linear-gradient(to bottom,#0d0c0b,#080807);color:var(--text);font-family:var(--sans);min-height:100vh}
body::before{content:"";position:fixed;inset:0;pointer-events:none;opacity:.04;background-image:linear-gradient(rgba(255,255,255,.08) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.08) 1px,transparent 1px);background-size:40px 40px}
.container{width:min(calc(100% - 32px),var(--max));margin:0 auto}.narrow{width:min(calc(100% - 32px),980px);margin:0 auto}
.eyebrow{text-transform:uppercase;letter-spacing:.42em;font-size:10px;color:var(--accent)}
.display{font-family:var(--serif);line-height:.92;letter-spacing:-.03em}.title{font-family:var(--serif);line-height:.96;letter-spacing:-.02em}
.lead{font-size:18px;line-height:1.8;color:var(--muted)}.body-copy{font-size:15px;line-height:1.95;color:var(--muted)}
.space-xxl{padding-block:100px}.space-xl{padding-block:72px}.space-lg{padding-block:56px}.space-md{padding-block:36px}
''',
'03-layout.css': '''
.site-header{position:sticky;top:0;z-index:20;padding-top:16px}.nav-shell{display:flex;align-items:center;justify-content:space-between;gap:18px;padding:14px 16px;border:1px solid rgba(138,93,55,.3);background:rgba(0,0,0,.42);backdrop-filter:blur(12px);border-radius:16px;box-shadow:0 16px 40px rgba(0,0,0,.35)}
.brand small{display:block}.brand-title{font-family:var(--serif);font-size:18px}.nav-links{display:flex;gap:8px;flex-wrap:wrap}.stack{display:grid;gap:22px}.grid-2{display:grid;gap:24px}.grid-3{display:grid;gap:16px}.grid-4{display:grid;gap:18px}
@media(min-width:900px){.grid-2{grid-template-columns:1fr 1fr}.grid-3{grid-template-columns:repeat(3,1fr)}.grid-4{grid-template-columns:repeat(4,1fr)}}
.hero{min-height:86svh;display:grid;gap:48px;align-items:center}.hero-rooms{display:grid;gap:16px}.hero-copy{max-width:780px}
@media(min-width:980px){.hero{grid-template-columns:1.08fr .92fr;gap:72px}.hero-rooms{grid-template-columns:1fr 1fr}}
.room-entries{display:grid;gap:22px}.relic-layout{display:grid;gap:34px}.two-column{display:grid;gap:28px}.split-hero{display:grid;gap:28px}
@media(min-width:980px){.relic-layout{grid-template-columns:.84fr 1.16fr;align-items:center}.two-column{grid-template-columns:.92fr 1.08fr}.split-hero{grid-template-columns:1.05fr .95fr;align-items:end}}
''',
'04-components.css': '''
.panel{border:1px solid var(--line);background:rgba(0,0,0,.18);border-radius:var(--radius-md);padding:28px}.panel-dark{border:1px solid var(--line);background:linear-gradient(to bottom,rgba(22,16,13,.94),rgba(10,9,8,.96));border-radius:var(--radius-md);padding:24px}.chip{display:inline-flex;align-items:center;gap:10px;padding:10px 14px;border-radius:12px;border:1px solid rgba(169,124,76,.45);background:rgba(214,166,109,.1);color:var(--text)}
.button{display:inline-flex;align-items:center;gap:10px;padding:12px 18px;border-radius:12px;border:1px solid rgba(169,124,76,.45);background:rgba(214,166,109,.1);color:var(--text);transition:.2s ease}.button:hover{background:rgba(214,166,109,.16)}
.nav-btn{padding:10px 14px;border-radius:12px;color:#ceb99e;transition:.2s ease}.nav-btn:hover,.nav-btn.active{background:rgba(214,166,109,.12);color:var(--text)}
.card-link{display:block;border:1px solid var(--line);border-radius:18px;background:linear-gradient(to right,rgba(23,16,13,.98),rgba(12,10,9,.98));padding:28px;transition:.2s ease;box-shadow:var(--shadow)}
.card-link:hover{transform:translateY(-2px);border-color:rgba(195,154,104,.32)}
.data-grid{display:grid;gap:1px;border:1px solid rgba(138,93,55,.22);background:rgba(81,58,42,.22);border-radius:14px;overflow:hidden}.data-grid .cell{background:rgba(0,0,0,.16);padding:18px}.data-grid .label{font-size:10px;text-transform:uppercase;letter-spacing:.32em;color:var(--accent)}.data-grid .value{margin-top:12px;font-size:15px;line-height:1.75;color:#e6d5bf}
@media(min-width:700px){.data-grid.cols-2{grid-template-columns:1fr 1fr}.data-grid.cols-3{grid-template-columns:repeat(3,1fr)}}
''',
'05-nav.css': '''
.mobile-nav{display:none}.footer-links{display:flex;gap:12px;flex-wrap:wrap}.crumbs{display:flex;gap:10px;flex-wrap:wrap;color:#cbb79a;font-size:14px}.crumbs span{opacity:.7}
''',
'06-home.css': '''
.room-door{padding:26px;border:1px solid var(--line);background:linear-gradient(to bottom right,rgba(47,29,22,.92),rgba(16,12,10,.96));border-radius:18px}.room-door h3{font-family:var(--serif);font-size:38px;margin:28px 0 0}.room-grid-link{padding:36px;border:1px solid var(--line);border-radius:18px;background:linear-gradient(to bottom right,rgba(47,29,22,.92),rgba(16,12,10,.96));display:block;transition:.2s ease}.room-grid-link:hover{transform:translateY(-2px)}
.room-grid-link p{max-width:36ch}
''',
'07-room.css': '''
.room-header{border:1px solid var(--line);border-radius:22px;padding:42px;background:linear-gradient(to bottom right,rgba(47,29,22,.92),rgba(16,12,10,.96))}.meta-strip{display:grid;gap:16px}.meta-strip .meta{padding:20px;border:1px solid var(--line);border-radius:12px;background:rgba(0,0,0,.14)}
@media(min-width:800px){.meta-strip{grid-template-columns:repeat(3,1fr)}}
''',
'08-relic.css': '''
.relic-shell{border:1px solid var(--line);border-radius:22px;padding:24px;background:linear-gradient(to bottom right,rgba(47,29,22,.92),rgba(16,12,10,.96))}.frame{position:relative;aspect-ratio:4/5;border:1px solid var(--line);border-radius:18px;padding:12px;background:linear-gradient(to bottom right,rgba(47,29,22,.92),rgba(16,12,10,.96));box-shadow:0 40px 100px rgba(0,0,0,.46)}.frame::before{content:"";position:absolute;inset:14px;border:1px solid rgba(195,154,104,.16);border-radius:14px}.frame::after{content:"";position:absolute;inset:30px;border:1px solid rgba(255,255,255,.05);border-radius:12px}
.frame-inner{position:relative;height:100%;display:flex;flex-direction:column;justify-content:space-between;padding:32px;border:1px solid rgba(195,154,104,.16);border-radius:12px;background:radial-gradient(circle at top,rgba(244,212,162,.08),transparent 26%),linear-gradient(to bottom,rgba(9,8,7,.78),rgba(16,12,10,.96))}
.glyph-circle{height:176px;width:176px;margin:0 auto;border-radius:999px;display:grid;place-items:center;font-size:70px;color:#d6ae79;border:1px solid rgba(195,154,104,.22);background:radial-gradient(circle,rgba(214,174,121,.16),rgba(0,0,0,0) 70%);box-shadow:inset 0 0 48px rgba(0,0,0,.44)}
.frame-mark{position:absolute;font-size:26px;color:rgba(214,174,121,.45)}.tl{left:28px;top:22px}.tr{right:28px;top:22px}.bl{left:28px;bottom:22px}.br{right:28px;bottom:22px}
''',
'09-context.css': '''
.context-grid{display:grid;gap:24px}@media(min-width:900px){.context-grid{grid-template-columns:1fr 1fr}}
''',
'10-effects.css': '''
.reveal{opacity:0;transform:translateY(12px);transition:.55s ease}.reveal.is-in{opacity:1;transform:none}.wall-kaun{background:linear-gradient(to bottom right,#2f1d16,#211712,#120e0c)}.wall-elytas{background:linear-gradient(to bottom right,#241913,#1b1410,#110d0b)}.wall-myst{background:linear-gradient(to bottom right,#1a1817,#121110,#0a0a09)}.wall-cataclysm{background:linear-gradient(to bottom right,#11100f,#0c0b0b,#060606)}
.link-arrow::after{content:" →"}
'''
}

for name, content in css_files.items():
    (assets_css/name).write_text(textwrap.dedent(content).strip()+"\n", encoding='utf-8')

# JS files
js_files = {
'00-data.js': f'window.MUSEU_DATA = {json.dumps({"rooms": rooms, "relics": relics}, ensure_ascii=False)};\n',
'01-utils.js': '''
window.MUSEU = window.MUSEU || {};
MUSEU.byRoom = function(slug){return (window.MUSEU_DATA.relics||[]).filter(r=>r.room===slug)};
MUSEU.room = function(slug){return (window.MUSEU_DATA.rooms||[]).find(r=>r.slug===slug)};
MUSEU.relic = function(slug){return (window.MUSEU_DATA.relics||[]).find(r=>r.slug===slug)};
MUSEU.escape = function(v){return String(v).replace(/[&<>\"]/g,s=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[s]))};
''',
'02-nav.js': '''
document.addEventListener('DOMContentLoaded',()=>{document.querySelectorAll('[data-nav]').forEach(el=>{if(el.getAttribute('href')===location.pathname.split('/').pop()||el.href===location.href)el.classList.add('active')})});
''',
'03-reveal.js': '''
document.addEventListener('DOMContentLoaded',()=>{const els=[...document.querySelectorAll('.reveal')];if(!('IntersectionObserver' in window)){els.forEach(el=>el.classList.add('is-in'));return}const io=new IntersectionObserver((entries)=>{entries.forEach(e=>{if(e.isIntersecting)e.target.classList.add('is-in')})},{threshold:.08});els.forEach(el=>io.observe(el))});
''',
'04-home.js': '''
document.addEventListener('DOMContentLoaded',()=>{const count=document.querySelector('[data-total-reliquias]');if(count)count.textContent=window.MUSEU_DATA.relics.length;});
''',
'05-room.js': '''
document.addEventListener('DOMContentLoaded',()=>{const mount=document.querySelector('[data-room-list]');if(!mount)return;const slug=mount.dataset.room;const items=MUSEU.byRoom(slug);mount.innerHTML=items.map(item=>`<a class="card-link reveal" href="../reliquias/${item.slug}.html"><div class="eyebrow">${item.code}</div><h2 class="title" style="font-size:42px;margin:18px 0 0">${item.name}</h2><p class="body-copy" style="max-width:42ch;margin:18px 0 0">${item.publicText}</p><div class="grid-2" style="margin-top:24px"><div class="panel"><div class="eyebrow">Objeto gravado</div><div class="title" style="font-size:28px;margin-top:14px">${item.object}</div><div class="body-copy" style="margin-top:8px">${item.objectDetail}</div></div><div class="panel"><div class="eyebrow">Rumor</div><div class="body-copy" style="margin-top:14px">${item.rumor}</div></div></div></a>`).join('');document.querySelectorAll('.reveal').forEach(el=>setTimeout(()=>el.classList.add('is-in'),20))});
''',
'06-relic.js': '''
document.addEventListener('DOMContentLoaded',()=>{const mount=document.querySelector('[data-relic-page]');if(!mount)return;const slug=mount.dataset.slug;const relic=MUSEU.relic(slug);const items=window.MUSEU_DATA.relics;const idx=items.findIndex(r=>r.slug===slug);const prev=items[(idx-1+items.length)%items.length];const next=items[(idx+1)%items.length];document.querySelector('[data-prev]').href=`${prev.slug}.html`;document.querySelector('[data-next]').href=`${next.slug}.html`;document.querySelector('[data-toggle-layer]').addEventListener('click',()=>{document.body.classList.toggle('show-archive');document.querySelectorAll('[data-archive]').forEach(el=>el.hidden=!document.body.classList.contains('show-archive'))})});
''',
'07-context.js': '''
document.addEventListener('DOMContentLoaded',()=>{const out=document.querySelector('[data-context-stats]');if(!out)return;const rooms=window.MUSEU_DATA.rooms;const relics=window.MUSEU_DATA.relics;out.innerHTML=rooms.map(room=>`<div class="meta"><div class="eyebrow">${room.name}</div><div class="body-copy" style="margin-top:10px">${relics.filter(r=>r.room===room.slug).length} peças</div></div>`).join('')});
''',
'08-theme.js': '''
document.addEventListener('DOMContentLoaded',()=>{const body=document.body;const wall=body.dataset.wall;if(wall)body.classList.add(`wall-${wall}`)});
''',
'09-guards.js': '''
window.addEventListener('error',()=>{});
''',
'10-footer.js': '''
document.addEventListener('DOMContentLoaded',()=>{document.querySelectorAll('[data-year]').forEach(el=>el.textContent=new Date().getFullYear())});
'''
}
for name, content in js_files.items():
    (assets_js/name).write_text(textwrap.dedent(content).strip()+"\n", encoding='utf-8')

common_head = '''
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="{root}assets/css/00-reset.css">
<link rel="stylesheet" href="{root}assets/css/01-tokens.css">
<link rel="stylesheet" href="{root}assets/css/02-base.css">
<link rel="stylesheet" href="{root}assets/css/03-layout.css">
<link rel="stylesheet" href="{root}assets/css/04-components.css">
<link rel="stylesheet" href="{root}assets/css/05-nav.css">
<link rel="stylesheet" href="{root}assets/css/10-effects.css">
<script src="{root}assets/js/00-data.js"></script>
<script src="{root}assets/js/01-utils.js"></script>
<script src="{root}assets/js/02-nav.js" defer></script>
<script src="{root}assets/js/03-reveal.js" defer></script>
<script src="{root}assets/js/08-theme.js" defer></script>
<script src="{root}assets/js/09-guards.js" defer></script>
<script src="{root}assets/js/10-footer.js" defer></script>
'''

def header(root=''):
    return f'''
<header class="site-header container">
  <div class="nav-shell">
    <a class="brand" href="{root}index.html"><small class="eyebrow">Museu Pirata</small><div class="brand-title">Poderes Zero do Imenso Mar</div></a>
    <nav class="nav-links">
      <a class="nav-btn" data-nav href="{root}index.html">Entrada</a>
      <a class="nav-btn" data-nav href="{root}alas/kaun.html">Kaun</a>
      <a class="nav-btn" data-nav href="{root}alas/elytas.html">Elytas</a>
      <a class="nav-btn" data-nav href="{root}alas/myst.html">Myst</a>
      <a class="nav-btn" data-nav href="{root}alas/cataclysm.html">Cataclysm</a>
      <a class="nav-btn" data-nav href="{root}contexto.html">Contexto</a>
    </nav>
  </div>
</header>
'''

def footer(root=''):
    return f'''
<footer class="container space-lg">
  <div class="panel">
    <div class="footer-links">
      <a href="{root}index.html">Entrada</a>
      <a href="{root}contexto.html">Contexto</a>
      <a href="{root}alas/kaun.html">Kaun</a>
      <a href="{root}alas/elytas.html">Elytas</a>
      <a href="{root}alas/myst.html">Myst</a>
      <a href="{root}alas/cataclysm.html">Cataclysm</a>
    </div>
    <p class="body-copy" style="margin-top:18px">Versão estática para abrir direto no navegador. <span data-year></span>.</p>
  </div>
</footer>
'''

# index
index = f'''<!doctype html>
<html lang="pt-BR"><head><title>Museu Pirata do Imenso Mar</title>{common_head.format(root='')}<link rel="stylesheet" href="assets/css/06-home.css"><script src="assets/js/04-home.js" defer></script></head>
<body data-wall="kaun">{header('')}
<main class="container space-md">
<section class="hero">
  <div class="hero-copy reveal">
    <div class="eyebrow">Museu Pirata do Imenso Mar</div>
    <h1 class="display" style="font-size:clamp(56px,8vw,118px);max-width:900px;margin:22px 0 0">Relíquias que sobreviveram tempo demais.</h1>
    <p class="lead" style="max-width:720px;margin-top:28px">Objetos gravados preservados como peças marítimas de valor indevido. Madeira, metal, silêncio e distância. <span data-total-reliquias></span> relíquias dispostas como acervo.</p>
    <div style="margin-top:28px"><a class="button" href="alas/kaun.html">Entrar na coleção</a></div>
  </div>
  <div class="hero-rooms reveal">
    {''.join([f'<div class="room-door {room["wall"]}"><div class="eyebrow">{room["subtitle"]}</div><h3>{room["name"]}</h3></div>' for room in rooms])}
  </div>
</section>
<section class="space-md grid-2">
  {''.join([f'<a class="room-grid-link reveal {room["wall"]}" href="alas/{room["slug"]}.html"><div class="eyebrow">{room["subtitle"]}</div><div class="title" style="font-size:54px;margin-top:22px">{room["name"]}</div><p class="body-copy" style="margin-top:18px">{room["lead"]}</p><div class="body-copy link-arrow" style="margin-top:28px;color:#e5c08a">Visitar ala</div></a>' for room in rooms])}
</section>
</main>{footer('')}</body></html>'''
(base/'index.html').write_text(index, encoding='utf-8')

# context
context = f'''<!doctype html><html lang="pt-BR"><head><title>Contexto — Museu Pirata</title>{common_head.format(root='')}<link rel="stylesheet" href="assets/css/09-context.css"><script src="assets/js/07-context.js" defer></script></head>
<body data-wall="elytas">{header('')}
<main class="narrow space-xl stack">
<section class="reveal"><div class="eyebrow">Contexto</div><h1 class="display" style="font-size:clamp(48px,6vw,86px);margin:22px 0 0">O objeto vem antes do dono.</h1><p class="lead" style="max-width:900px;margin-top:24px">Objetos Gravados não pertencem a sangue, classe ou linhagem. Respondem a toque, posse, presença e estopim. Quanto maior a raridade, maior a chance de o corpo pagar a conta.</p></section>
<section class="context-grid">
 <div class="panel reveal"><div class="eyebrow">Premissas</div><div class="body-copy" style="margin-top:18px">Qualquer pessoa pode usar o objeto ao tocá-lo e carregá-lo.<br>O Objeto Gravado é permanente e não pode ser roubado.<br>A transferência de posse só acontece por vontade de quem detém o item.<br>Não há ritual de ativação; há posse, presença e estopim.</div></div>
 <div class="panel-dark reveal"><div class="eyebrow">Camadas de informação</div><div class="body-copy" style="margin-top:18px"><strong style="color:var(--text)">Pública</strong> — leitura segura para jogadores, rumor, presença, descrição e efeito resumido.<br><strong style="color:var(--text)">Expandida</strong> — custo integral, preço no corpo e observações sensíveis de arquivo.<br>O desenho do site foi feito para esconder e revelar sem perder composição.</div></div>
</section>
<section class="panel reveal"><div class="eyebrow">Acervo por ala</div><div class="meta-strip" data-context-stats style="margin-top:18px"></div></section>
</main>{footer('')}</body></html>'''
(base/'contexto.html').write_text(context, encoding='utf-8')

# room pages
for room in rooms:
    html = f'''<!doctype html><html lang="pt-BR"><head><title>{room['name']} — Museu Pirata</title>{common_head.format(root='../')}<link rel="stylesheet" href="../assets/css/07-room.css"><script src="../assets/js/05-room.js" defer></script></head>
<body data-wall="{room['slug']}">{header('../')}
<main class="container space-lg stack">
<section class="room-header {room['wall']} reveal">
  <div class="split-hero">
    <div><div class="eyebrow">Ala do museu</div><h1 class="display" style="font-size:clamp(54px,7vw,100px);margin:22px 0 0">{room['name']}</h1><p class="lead" style="max-width:760px;margin-top:22px">{room['lead']}</p></div>
    <div class="panel">{room['note']}</div>
  </div>
</section>
<section class="meta-strip reveal">{''.join([f'<div class="meta">{m}</div>' for m in {k:v for k,v in zip(['Kaun','Elytas','Myst','Cataclysm'], [['2 a 5 cópias por tipo', 'sem marca corporal', 'mercado e arsenal'], ['único por tipo','sem marca fixa','coleções privadas e capitães'], ['único por tipo','marca visível no portador','lendas vivas e antagonistas'], ['único por tipo','preço permanente e grave','paradeiro desconhecido']])}[room['name']]])}</section>
<section data-room-list data-room="{room['slug']}" class="room-entries"></section>
</main>{footer('../')}</body></html>'''
    (alas_dir/f"{room['slug']}.html").write_text(html, encoding='utf-8')

# relic pages
for relic in relics:
    room = next(r for r in rooms if r['slug']==relic['room'])
    html = f'''<!doctype html><html lang="pt-BR"><head><title>{relic['name']} — Museu Pirata</title>{common_head.format(root='../')}<link rel="stylesheet" href="../assets/css/08-relic.css"><script src="../assets/js/06-relic.js" defer></script></head>
<body data-wall="{relic['room']}">{header('../')}
<main class="container space-lg stack" data-relic-page data-slug="{relic['slug']}">
<div class="crumbs"><a href="../index.html">Entrada</a><span>/</span><a href="../alas/{relic['room']}.html">{room['name']}</a><span>/</span><strong>{relic['name']}</strong></div>
<section class="relic-shell reveal {room['wall']}">
  <div class="relic-layout">
    <div class="frame">
      <div class="frame-mark tl">{relic['glyph']}</div><div class="frame-mark tr">{relic['glyph']}</div><div class="frame-mark bl">{relic['glyph']}</div><div class="frame-mark br">{relic['glyph']}</div>
      <div class="frame-inner">
        <div style="text-align:center;padding-top:12px"><div class="eyebrow">Objeto gravado</div><div class="title" style="font-size:42px;margin-top:18px">{relic['object']}</div><div class="body-copy" style="margin:10px auto 0;max-width:34ch">{relic['objectDetail']}</div></div>
        <div class="glyph-circle">{relic['glyph']}</div>
        <div class="grid-2"><div class="panel"><div class="eyebrow">Raridade</div><div class="body-copy" style="margin-top:10px;color:var(--text)">{relic['rarity']}</div></div><div class="panel"><div class="eyebrow">Estopim</div><div class="body-copy" style="margin-top:10px;color:var(--text)">{relic['trigger']}</div></div></div>
      </div>
    </div>
    <div class="stack">
      <div><div class="eyebrow">Sala dedicada · {room['name']}</div><h1 class="display" style="font-size:clamp(48px,6.5vw,92px);margin:22px 0 0">{relic['name']}</h1><p class="lead" style="max-width:760px;margin-top:22px">{relic['publicText']}</p></div>
      <div class="data-grid cols-2"><div class="cell"><div class="label">Código</div><div class="value">{relic['code']}</div></div><div class="cell"><div class="label">Campo</div><div class="value">{relic['field']}</div></div><div class="cell"><div class="label">Raridade</div><div class="value">{relic['rarity']}</div></div><div class="cell"><div class="label">Circulação</div><div class="value">{relic['circulation']}</div></div></div>
    </div>
  </div>
</section>
<section class="two-column">
  <div class="stack"><div class="panel reveal"><div class="eyebrow">Fenômeno</div><div class="title" style="font-size:42px;margin-top:18px">{relic['phenomenon']}</div></div><div class="panel reveal"><div class="eyebrow">Sinal de ativação</div><div class="body-copy" style="margin-top:18px">{relic['signal']}</div></div></div>
  <div class="stack"><div class="panel-dark reveal"><div class="eyebrow">Objeto gravado</div><div class="body-copy" style="margin-top:18px">{relic['object']} — {relic['objectDetail']}</div></div><div class="panel-dark reveal"><div class="eyebrow">Estopim</div><div class="body-copy" style="margin-top:18px">{relic['trigger']}</div></div><div class="panel-dark reveal"><div class="eyebrow">Efeito</div><div class="body-copy" style="margin-top:18px">{relic['effect']}</div></div><div class="panel-dark reveal"><div class="eyebrow">Rumor / circulação</div><div class="body-copy" style="margin-top:18px">{relic['rumor']}</div></div></div>
</section>
<section class="grid-2"><div class="panel reveal"><div class="eyebrow">Inscrição de acervo</div><div class="body-copy" style="margin-top:18px">A sala sustenta presença antes de sustentar volume. Primeiro a peça. Depois a natureza dela. Depois o arquivo técnico.</div></div><div class="panel-dark reveal"><div style="display:flex;justify-content:space-between;align-items:center;gap:16px"><div class="eyebrow">Preço ou marca</div><button class="button" type="button" data-toggle-layer>Alternar camada</button></div><div class="body-copy" style="margin-top:18px">{('Conteúdo integral preservado para acesso expandido.' if relic['rarity']=='Cataclysm' else 'A camada pública preserva o peso da peça sem abrir toda a cobrança que ela impõe ao portador.')}</div><div class="body-copy" data-archive hidden style="margin-top:18px;border-top:1px solid var(--line);padding-top:18px"><strong style="color:var(--text)">Preço:</strong> {relic['cost']}<br><br><strong style="color:var(--text)">Arquivo expandido:</strong> {relic['archive']}</div></div></section>
<div style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;border-top:1px solid var(--line);padding-top:28px"><a class="button" data-prev href="#">← Peça anterior</a><a class="button" data-next href="#">Próxima peça →</a></div>
</main>{footer('../')}</body></html>'''
    (reliquias_dir/f"{relic['slug']}.html").write_text(html, encoding='utf-8')

# README
readme = '''# Museu Pirata do Imenso Mar — versão estática

Esta versão foi feita em HTML, CSS e JavaScript puros para abrir direto no navegador, sem npm, sem Node e sem servidor.

## Como abrir

1. Extraia o ZIP.
2. Entre na pasta `museu-pirata-static`.
3. Clique duas vezes em `index.html`.

Se o Windows perguntar com qual programa abrir, escolha seu navegador.

## Estrutura

- `index.html` — entrada
- `contexto.html` — contexto do mundo
- `alas/` — páginas das 4 alas
- `reliquias/` — páginas individuais das 20 relíquias
- `assets/css/` — 11 arquivos CSS
- `assets/js/` — 11 arquivos JS

## Observação

Tudo funciona offline, abrindo por arquivo local.
'''
(base/'README.txt').write_text(readme, encoding='utf-8')

# zip
zip_path = Path('/mnt/data/museu-pirata-static.zip')
with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
    for path in base.rglob('*'):
        if path.name == 'generate_site.py':
            continue
        z.write(path, path.relative_to(base.parent))
print(zip_path)
