# Artes de alto padrão no estilo Photoshop

> **Cópia.** O original fica na Central e é atualizado todo dia. Não edite aqui.
> **Para:** todas as equipes que fazem arte, capa, card, flyer, cartaz ou thumbnail.
> **Pesquisa:** YouTube, 10 vídeos novos por dia, a pedido do Lindson (começou em 26/12/2026).
> **Volume:** 120 vídeos até agora. Lista e diário ficam na Central: `dados/agencia/referencias/photoshop-alto-padrao/`.
> **Como foi estudado:** a fala de cada aula lida inteira e algumas cenas conferidas na tela. Não é o vídeo assistido segundo a segundo.
> Referência é para estudo. Nunca copie layout, foto ou texto de outro designer.

**Este guia não derruba nenhuma regra da casa.** Continua proibido montar foto que finge cena real com pessoa de verdade (pôr alguém num lugar, evento ou companhia onde não esteve). O que vale aqui: recorte da pessoa sobre **fundo gráfico** da arte, luz, cor, textura, texto e acabamento. As técnicas de cenário servem para cenas sem pessoa real.

## 1. A ordem do trabalho
1. **Ideia e hierarquia:** decida o que o olho vê primeiro, segundo e terceiro.
2. **Fotos que combinam:** mesma direção e dureza de luz. Foto ruim escolhida no começo não tem conserto no fim.
3. **Recorte** com máscara, nunca apagando a foto.
4. **Posição e tamanho** (linha do horizonte, se houver chão).
5. **Brilho → saturação → cor**, nessa ordem.
6. **Sombra** (contato, projetada e no corpo).
7. **Luz do fundo na pessoa** (contorno e ambiente).
8. **Profundidade:** algo atrás, a pessoa no meio, algo desfocado na frente.
9. **Texto e detalhes.**
10. **Acabamento único por cima de tudo:** cor, contraste, nitidez e grão.

**Três travas para não se perder (Texturelabs):** arte com muita camada desanda rápido.
- Até a hora da cor final, use só os modos Normal e Screen (e Multiply nas sombras).
- Escolha **um** elemento para separar os planos (fumaça, brilho ou névoa) e repita só ele, em tamanhos diferentes.
- Travou? Desligue as camadas uma a uma. Quase sempre é uma só que está sobrando.

## 2. Hierarquia (o que faz a arte comunicar)
- **Gancho principal:** o elemento com mais contraste e leitura. Só um.
- **Gancho secundário:** perto do principal, completa a ideia.
- **Apoio:** data, nome, link, selo. Pequeno, mas legível no celular.
- Cinco ferramentas para criar ordem: **contraste, tamanho, cor, espaço e direção**. Podem ser somadas.
- Teste: olhe a arte por um segundo, bem pequena. O que você viu primeiro é o que devia ser visto?
- Se tudo grita, nada aparece. No vídeo 6, a versão ruim tinha todos os elementos grandes, brigando. A correção foi um elemento enorme e a pessoa pequena, para dar escala.

## 3. Recorte limpo
- Seleção automática (Select Subject na nuvem) resolve o grosso. O resto é à mão, com pincel na máscara.
- Em Select and Mask: subir o contraste (perto de 20%) e **encolher a borda** (Shift Edge negativo) para matar o contorno claro da foto antiga.
- Ponha uma **cor sólida provisória** atrás para enxergar as falhas. Confira no claro e no escuro.
- Cabelo: pincel de refino; se não sair, pintar fios com pincel próprio ou tingir a sobra com a cor do fundo (modo Color + Blend If).
- Sobra de 1 pixel claro: filtro Minimum na máscara, valor pequeno.
- Fio claro que some só se comer a borda: faça o contrário (Texturelabs). Deixe a máscara quieta e **empurre a cor de dentro para fora**: selecione uma faixa de 5 px na beirada da foto e passe o Minimum perto de 3, ou carimbe a cor vizinha. Guarda dedo, orelha e fio de cabelo.
- Transforme em **objeto inteligente** antes de redimensionar. Prefira reduzir; ampliar borra.

**Quando o cabelo não sai (aulas de PHLEARN, Brendan Williams e PiXimperfect):**
- **Canais:** duplicar o canal com mais contraste entre cabelo e fundo (quase sempre o azul), exagerar no Levels, virar seleção e usar só na região do cabelo.
- **Franja clara:** cor sólida colhida do cabelo, presa à pessoa, com a máscara dela invertida. Tinge só a beirada.
- **Cinza na máscara:** pincel em Overlay, branco nos fios e preto no fundo.
- Fundo original muito cheio: pintar alguns fios novos é mais rápido que salvar os antigos.

**Sem recortar, pelo brilho (Blend If, Photoshop Training Channel):** dois cliques ao lado do nome da camada. O controle de cima esconde partes dela; o de baixo deixa o fundo passar na frente (nuvem cobrindo o objeto). Segure Alt para partir o controle ao meio e a passagem ficar macia. Para trocar um céu claro, use o canal azul.

**Véu, renda, asa e plástico fino (PiXimperfect):** só sai bem de fundo liso ou de uma cor só. Com fundo cheio, troque a foto.
1. Tecido fino: pincel de refino por cima da parte transparente **inteira**, não só na borda.
2. Fundo de uma cor: selecione essa cor (Color Range), inverta e vire máscara. Limpe com pincel preto em Overlay.
3. Tire a cor antiga que ficou **dentro** da transparência, mirando só nela.
4. Em fundo escuro ou colorido, use duas cópias: a de baixo em Multiply, a de cima normal e só na parte sólida.

**Foto pequena do cliente (Brendan Williams):** peça primeiro o arquivo original, sem passar pelo WhatsApp. Se não existir:
1. Amplie até perto de 3000 px no lado maior (Image Size, Preserve Details 2.0), com redução de ruído perto de 50. No máximo, a pele vira plástico.
2. Nitidez por High Pass em Overlay, perto de 40%.
3. Use a pessoa pequena na arte. Ampliar suaviza o quadriculado, mas não cria detalhe que a foto não tem.

## 4. Encaixe de brilho e cor
**Brilho.** Crie uma camada Preto e Branco por cima de tudo, só para conferir. Com Curves ou Levels preso à pessoa, iguale o preto mais escuro e o branco mais claro aos do fundo. Se convence em preto e branco, convence em cor. Na dúvida, um pouco escuro é melhor que um pouco claro. Use o modo Luminosity para não mexer na cor.

**Saturação.** Compare com o fundo. Pessoa saturada demais denuncia a montagem. Existe a "máscara de saturação" (Selective Color: cores com preto em −100, neutros com preto em +100): claro = saturado, escuro = apagado.

**Cor.** Dois caminhos:
- Rápido: Curves, Alt + Auto, "Find Dark & Light Colors", colher a sombra e a luz **do fundo, perto da pessoa**; modo Color; opacidade perto de 70%. Não salvar como padrão.
- Fino: canais do Curves. Oposto de vermelho é ciano, de verde é magenta, de azul é amarelo. Tire a cor que sobra puxando para a oposta.

Longe = mais claro, com menos contraste, menos saturado e com a cor do céu. Perto = escuro e contrastado.

**O céu manda (Nour Art):** em cenário, acerte primeiro a cor do céu ou da luz principal e só depois encaixe o resto, um plano por vez. Sol baixo pede luz quente e sombra fria em **todas** as camadas.

**Encaixe por IA (Harmonize, Photoshop Training Channel):** um clique iguala luz, cor e sombra do objeto com o fundo. Serve para **produto e objeto**; nunca para pôr pessoa real em outro lugar nem trocar rosto.
- A saída tem no máximo 1024 × 1024 px. Corte a tela perto do objeto (sem apagar o resto), deixando espaço para a sombra, gere e depois abra a tela de novo.
- Devolva o grão e a nitidez que a IA apaga.
- Confira rótulo, logo e cor do produto: a IA redesenha a peça. No exemplo dos óculos, a lente perdeu a cor.

**Trocar a cor de um produto ou peça (PiXimperfect):**
- **Já tem cor:** Hue/Saturation mirando só aquela cor. Se ela for parecida com a pele, máscara antes.
- **É branco:** cor sólida em Multiply; as dobras continuam.
- **Branco para preto, ou preto para branco:** primeiro o brilho, com Curves, depois a cor. Guarde um pouco de luz nas partes claras, senão vira mancha chapada. O recorte tem que ser perfeito.

Serve para mostrar as cores que o cliente vende mesmo. Não anuncie cor que não existe.

**Perspectiva (tutvid), antes da cor.** Para objeto e produto em cenário:
1. Ache a linha do horizonte do fundo.
2. No objeto, prolongue duas retas que na vida real são paralelas (base e topo das rodas, tampa e base da caixa). Onde se cruzam é o ponto de fuga.
3. Suba ou desça o objeto até esse ponto cair no horizonte. Depois só ande para os lados e redimensione **a partir do ponto de fuga**.
4. Horizonte alto na foto = câmera olhando para baixo. Se os ângulos forem muito diferentes, troque a foto.

## 5. Sombra
- **Contato:** bem escura e fina onde a coisa toca o chão.
- **Projetada:** segue a direção da luz, é mais dura perto do objeto e mais macia longe.
- **Geral:** elipse muito desfocada na base, Multiply, perto de 20%.
- **No corpo:** Curves escuro com máscara preta, pintando com pincel macio e fluxo baixo, só no lado oposto à luz.
- A cor da sombra é colhida da cena. Preto puro parece falso.

**As três sombras que fazem o objeto pousar (PiXimperfect):** a longa, que desfoca e some com a distância; um reflexo leve, perto de 28%; e a de contato, fina e escura. Se só der tempo de fazer uma, faça a de contato.

Sol direto = borda dura. Dia nublado ou estúdio = borda macia. A sombra fica do lado oposto à luz **mais forte** da cena.

## 6. Luz (onde nasce o ar de cartaz)
**Fundo com brilho atrás da pessoa (vídeo 10):**
1. Fundo escuro puxado da cor da roupa ou da marca.
2. Três toques de pincel macio, cada um menor e mais claro: cor média, clara, quase branca. Fluxo de 60 a 80%.
3. Passe essa luz para a pessoa: cópia do fundo com desfoque perto de 150, em Screen, só na borda dela (máscara contraída 15 px e invertida). Outra cópia em Soft Light a 20%.
4. Bloom: cópia de tudo com desfoque, Screen a 40%, só nas áreas de luz.

**Luz de contorno (vídeos 5 e 9):** cor da luz do fundo, bem clara, pincel macio com **fluxo de 2 a 5%**, várias passadas, só no lado de onde a luz vem. Se todo o contorno brilha, virou adesivo.

**Detalhe que vende (vídeo 5):** pontinho de luz da mesma cor nos olhos e na maçã do rosto.

**Luz sem lavar a cor:** clarear com branco deixa a pele cinza. Use Exposure (ou a própria cor mais clara) e pinte também nariz, bochecha e ombro, não só a borda.

**Brilho forte:** some quatro cópias desfocadas (perto de 5, 15, 115 e 300 px) em Screen, com o fundo já escurecido. Um desfoque só parece mancha.

**Volume no rosto:** duas camadas de Curves, uma clara e uma escura, riscadas seguindo a luz que já existe e fundidas com feather perto de 60; grupo a 60% ou menos. Não muda traço nem tom de pele.

**Luz do cenário que toca o assunto (PiXimperfect):** para cada luz forte atrás, acenda a borda vizinha. Curves preso ao recorte, **clareando as sombras** e puxando para a cor da luz; máscara preta e pincel com fluxo de 5 a 10%.

**Borda no mesmo foco do fundo:** fundo desfocado com recorte afiado parece papel colado. Desfoque um pouco só a beirada; rosto e olhos ficam nítidos.

**Fundo desfocado sem aura (PHLEARN):** desfocar a foto inteira espalha a cor da pessoa em volta dela.
1. Recorte a pessoa numa camada.
2. Na camada de baixo, **apague a pessoa** e preencha com o fundo. Pode ficar imperfeito.
3. Desfoque só essa camada, mais forte quanto mais longe, e ponha perto de 20% de grão.
4. Fio de cabelo claro volta com uma cópia da foto em Lighten, só ali.

**Vidro e líquido (Q28a):** separe a foto da garrafa em duas cópias, a dos escuros em Multiply e a dos claros em Screen, e o fundo aparece através dela. Uma versão desfocada do cenário dentro do vidro e reflexos de luz no chão completam. Na água, o reflexo tem que mostrar tudo o que está na margem.

**Duas luzes coloridas (Photoshop Aí):** foto que já tem luz nas duas laterais, sobre fundo escuro. De cada lado, um mapa de cor que vai do preto até a cor da luz, com máscara muito macia. Deixe o **centro do rosto na cor natural**, limpe a cor de cima dos olhos e repita as duas cores no fundo, em Overlay. Sem a cor no fundo, a pessoa parece colada.

**Neon (Spoon Graphics):** miolo branco, tubo na cor, um brilho curto e um médio em Linear Dodge, e um terceiro enorme a 20%. Passe o tubo por trás da pessoa num ponto e pela frente em outro. A cor dele pega só nas **partes claras** dela, nunca nas sombras.

**Raios de luz (Texturelabs):** forma preta na frente de uma mancha branca, fundo preto e desfoque radial repetido, em Screen. O centro do desfoque é de onde a luz sai: para vir de cima, ponha esse centro acima da arte. Uma cor só por cima junta tudo.

**Névoa:** cor clara com fluxo baixo entre a pessoa e o fundo, e um pouco na frente do ombro. Cola as camadas.

**Dia virando noite (photoshopCAFE), para cenário sem pessoa real:** duas versões da mesma foto, uma azul e escura e outra quente e clara. Uma máscara acende a versão quente nesta ordem:
1. a lâmpada e as janelas;
2. a **poça de luz** no chão e na parede, com pincel macio a 60% (chão molhado pede borda mais dura);
3. as beiradas viradas para a lâmpada, com pincel fino a 40%.

**Água (Envato):** respingo fotografado em fundo preto, em Screen. Separe em vários pedaços e entorte cada um para **seguir a curva do produto**; nunca repita o mesmo desenho de gota. Para cena debaixo d'água, uma textura de água em preto e branco, desfocada, em Color Dodge, faz a luz ondulada no fundo.

**Chuva e chão molhado (Spoon Graphics), para rua sem pessoa real:** o chão convence mais que os pingos.
1. Copie a cena, vire de cabeça para baixo e ponha no chão em Color Dodge, com desfoque perto de 4 px.
2. Abra falhas nesse reflexo com uma textura de nuvem achatada: são as poças.
3. Chuva em três camadas de ruído borrado na mesma direção, em Screen: miúda e curta ao longe, grande e comprida perto. Apague pedaços para não ficar uniforme.

Funciona em foto noturna, com luzes acesas.

**Partículas saindo (Photoshop Tutorials):** duas cópias do objeto. A normal perde pedaços na borda; a outra, esticada para o lado, só aparece onde o pincel de partículas passa. Um lado só, tamanhos variados e pincel girado a cada toque. Use em produto ou objeto, não em pessoa real.

**Rastro de velocidade (Game Changer Design):** cópia desfocada no caminho do movimento, saindo só **para trás**. Apague o rastro do rosto, da marca e da parte da frente. Serve para moto de entrega, carro e produto.

**Fogo e brasa (Nemanja Sekulic):** foto de fogo em fundo preto, em Screen, com os pretos fechados no Levels para sumir o retângulo. Molde a chama na forma do objeto. Depois pinte a luz dela, em Color Dodge com opacidade baixa, no que está perto. Sem essa luz, o fogo parece figurinha. Textura nova sobre um objeto só ganha volume com uma cópia dele em preto e branco por cima, em Overlay.

## 7. Texto e cartaz
- Fonte grande e pesada como parte do desenho, não legenda jogada em cima.
- A pessoa pode cobrir um pedaço da letra ou sair da moldura. Isso dá profundidade. **Confira se a palavra continua legível.**
- Detalhes pequenos (linhas, listas, números, ícones) enchem com intenção. Todos na mesma cor e no mesmo efeito.
- Textura: grão, papel, metal em Multiply, borda gasta. Um toque de ruído **antes** do Threshold guarda mais detalhe na foto de alto contraste.
- Placa ou botão: retângulo com textura presa e um fio mais claro na borda.

**Tipografia em números (GraphiqVibe):**
- Título 5 vezes maior que o texto; em cartaz pode chegar a 15, se o pequeno continuar legível.
- Pule um peso da fonte: Regular com ExtraBold, não com Bold.
- Uma fonte, no máximo duas. Um alinhamento só. Nenhuma palavra sozinha na última linha.
- A forma da letra já passa sentimento. Saiba dizer por que escolheu aquela.

**Duas fontes que combinam (Kittl):** têm que ser bem diferentes; parecidas brigam.
- Pares seguros: com serifa e sem serifa; larga e pesada com manuscrita fina; a mesma fonte em dois pesos.
- Em nome e subtítulo, comece com a segunda linha em um terço da primeira. Isso não muda a regra do título 5 vezes maior que o texto corrido.
- As duas linhas não devem terminar com a mesma largura por acaso: ou a de baixo fica claramente mais curta, ou o bloco é alinhado de propósito.
- Subtítulo fino e pequeno melhora com as letras mais abertas.

**Espaço entre letras (Will Paterson):** título grande precisa de ajuste à mão, letra por letra.
- O vão tem que **parecer** igual, não medir igual. Imagine água enchendo cada vão: a mesma quantidade em todos.
- Letra redonda (O, C, G) chega mais perto da reta (H, I, N). Reta com reta fica mais solta.
- Comece pelo pior par. Depois desfoque a palavra ou aperte os olhos: buraco e aperto aparecem na hora.

**Título em bloco (Luiz Viana Designer):** palavra curta partida em duas ou três linhas bem pesadas, com uma linha manuscrita cruzando por cima. Só parta se der para ler de primeira.

**Texto atrás da pessoa:** só convence com a **sombra dela sobre a letra**. Escureça um pouco o fundo para o texto saltar. Variação: letra cheia atrás e só o contorno na frente.

**Letra com cara de impressa (Bracken):** arredonde de leve os cantos, entorte a borda em duas escalas (uma onda larga e um tremor fino) e abra pequenas falhas por dentro. Compare com um impresso real ampliado. Se o efeito aparece de longe, passou do ponto.

**Impresso antigo de poucas cores (Spoon Graphics):** três cores e papel, nada mais. Separe **cada cor numa camada**, entorte a borda, abra falhas de tinta e desloque uma delas alguns pontos, para aparecer um fio de papel no encontro. Aqui, letra esticada para encher a linha é permitida; fora desse estilo, não.

**Arte em tecido, sacola, bandeira ou parede (PiXimperfect e photoshopCAFE):**
1. **Base neutra:** tire perto de 60% da cor do material, senão ela suja a arte.
2. **Dobra:** mapa tirado do canal com mais contraste, com desfoque leve. Força perto de 4 em pano quase liso e de 10 em pano com dobra; muito acima disso a borda serrilha. Incline a arte no ângulo da peça antes.
3. **Duas cópias da arte:** uma em Multiply, para as sombras, e outra em Screen, só nas partes claras do material. Só com Multiply, o brilho do pano some.
4. **Desfoque de 0,5 a 1 px:** impresso nunca é tão nítido quanto o arquivo.
5. **Menos cor nas sombras** e pretos da arte um pouco mais claros.

Só para mockup de peça, nunca para pôr marca na roupa de pessoa real.

**Retrato em quatro cores, estilo cartaz de rua (Texturelabs):** preto, branco e dois tons do meio.
1. Recorte de borda dura, sem nada macio.
2. Abra as sombras da foto e simplifique várias vezes (filtro de pintura a óleo), até virar mancha limpa.
3. Nos olhos e na boca, volte a versão menos simplificada. É o que guarda a semelhança.
4. Reduza a quatro tons e troque cada um por uma cor da marca. Tudo o que entrar (raios, flor, pontos) obedece às mesmas quatro.

Salva foto fraca de cliente, desde que o rosto tenha luz e sombra bem marcadas.

**Fotocópia puxada (LetsPhotoshop):** duas cópias borradas na horizontal (500 e 1000 px numa foto de 2000), com o centro do rosto limpo. Por cima, preto e branco, linhas finas e grão, tudo na **mesma direção**. Bom para música, moda e evento; não use em retrato de político nem de profissional de saúde.

**Palavra atravessada por um objeto (Alisson Pawilak):** palavra enorme atrás do objeto e, por cima, só o contorno fino dela. O pedaço coberto continua legível.

**Cartaz bruto (DGH Graphic Design):** título gigante de borda gasta, fotos de tamanhos diferentes presas na grade (a larga ocupa duas colunas, o retrato uma) e um único efeito de pontos e papel sobre tudo. Iguale a luz das fotos **antes** do efeito. Preto e papel, com a cor guardada para um ou dois detalhes.

**Anúncio de revista antiga (Jesse Nyberg):** foto grande em cima, frase forte no pé dela, coluna de texto pequeno embaixo e produto no canto. Letras e linhas bem juntas (perto de −25). A frase é metade da arte: escreva antes de cuidar do acabamento. A textura é real: imprima pequeno, escaneie e amplie, ou ponha papel e fotocópia escaneados em Darken, perto de 70%.

**Dupla exposição (PHLEARN):** silhueta escura em fundo claro e a segunda foto em Screen, que aparece só dentro da pessoa. As duas precisam de contraste forte; foto de luz espalhada vira mancha. A segunda foto conta o assunto (cidade, mapa, lavoura) e não pode parecer lugar onde a pessoa esteve.

**Ouro sem Photoshop pesado (Texturelabs):** letra em tons de cinza com relevo e um mapa de cores de ouro por cima. Quem faz o reflexo são os cinzas.

**Textura:** uma textura real, cinza e neutra, em Overlay, vale mais que vinte. Clara vai em Multiply, escura em Screen. Tem que combinar com o tema.

**Colagem de papel (Texturelabs):** reduza a foto a 4 tons chapados e preencha cada tom com um papel ou recorte de revista diferente. Funciona com retrato de luz dramática e forma simples; foto cheia de detalhe vira confusão.

**Papel rasgado (Spoon Graphics):** uma faixa rasgada no meio da foto mostra outra imagem, ou a mesma em cor com o resto em preto e branco. A borda é papel de verdade, escaneado. Sombra perto de 20 px, em Overlay a 50%, caindo para dentro do rasgo. Alinhe a foto de baixo com a de cima. Com pessoa real, só a versão da mesma foto.

**Recorte de tesoura (iamrealism):** a mesma forma em três camadas: a foto, um fio de papel cinza-claro um pouco maior e torto, e uma sombra cinza-escura, desfocada e deslocada uns 3 px. Grão só no pedaço e pretos mais claros nele. Corte com retas, como tesoura de verdade. Serve para destacar um detalhe da própria foto.

**Vidro canelado (Learn Creative):** foto inteira distorcida, em cinza e com grão, e uma faixa vertical nítida e em cor no ponto principal. O olho vai direto para a faixa. Frase curta ao lado, no vazio.

**Modos de mescla, o que decorar:** Multiply some com o branco; Screen some com o preto; Overlay e Soft Light somem com o cinza médio; Color muda a cor sem mexer na luz.

## 8. Acabamento final
Junte tudo em uma camada nova (Ctrl+Alt+Shift+E), transforme em objeto inteligente e use o Camera Raw:
- temperatura para um lado só (frio ou quente), sombras em uma cor e luzes na oposta, de leve;
- textura e clareza perto de 20;
- nitidez só nas bordas (Alt no controle Masking);
- **grão perto de 10** em tudo. Quem desfoca o fundo perde o grão, e isso denuncia a montagem;
- partículas em Screen, sempre fora do rosto.

**Cor em ordem (Ronnix):** contraste, meio-tom quente, sombra fria, depois cor por cor. Vibrance no lugar de Saturation. Todas as fotos da arte recebem o **mesmo** ajuste.

**Pele fora do banho de cor (PHLEARN):** ao pintar sombras de azul ou verde, proteja a pele com uma máscara tirada do **canal vermelho**, que é onde ela aparece mais clara. Sai mais suave que a seleção por cor.

**Tirar cor que sobrou:** camada com a cor da mancha, invertida, em modo Color, de 20 a 30%, só nas luzes ou só nas sombras.

**Pausa:** saia da arte uns 10 minutos antes de aprovar a cor. O olho se acostuma com o exagero.

**Pele sem virar porcelana (Brendan Williams):** a separação de frequência põe a textura numa camada e a cor em outra; suavize só a cor, em áreas pequenas, sem cruzar cabelo nem contorno. Na casa, use só para mancha de luz e brilho da foto. Não muda traço, idade nem tom de pele.

**Pele com cor errada (PiXimperfect):** serve para tirar mancha de cor da foto, nunca para mudar o tom da pessoa.
1. Tire primeiro o que sobra (verde, por exemplo), mirando só essa cor.
2. Rosto e pescoço diferentes: monte um mapa de cor com a sombra e a luz **da própria pele**. Teste num risco; quando o risco sumir, está certo.
3. Aplique na pele em modo Color, perto de 60%, sem pegar boca, olhos e bochecha. Um pouco de diferença é natural.

**Dente e olho sem azul (Ronnix):** não esfrie a cor. Clareie pouco e tire **parte** da saturação, só no branco. Se alguém notar, passou do ponto. Não mude o formato do dente.

**Comida que dá fome (tutvid):**
1. Marque os defeitos numa camada de anotação antes de limpar. Assim nada escapa e você não limpa demais.
2. Acerte o branco por algo branco de verdade: clara do ovo, prato, guardanapo.
3. Aqueça **cada parte separada**, em Soft Light com máscara: pão e batata em laranja queimado, carne e bacon em vermelho. O branco fica sem cor nenhuma.
4. Escureça as frestas entre as camadas do lanche e acenda só os brilhos que já existem.
5. Lanche gorduroso pede tom escuro e rico; salada pede foto clara e leve.

O retoque melhora a foto, não o produto: não invente ingrediente nem aumente a porção do cliente.

**Lanche em cima da mesa (Multiforme Academy):** escolha fotos que já tenham a mesma cor e a mesma luz; isso poupa metade do ajuste. Faça sombra em **cada** encosto (lanche na tábua, tábua na mesa) e escureça a lateral da tábua que não recebe luz. Título em duas linhas da mesma largura, com o lanche cobrindo só o pé das letras. Batata ou folha borrada na frente dá profundidade.

**Cardápio e folheto de comida (Brandon Shepherd):**
- **Frente:** a comida gigante cobre um bloco de palavras repetidas, que vira fundo. Uma das repetições tem que ficar legível.
- **Bloco de palavras:** junte tudo num retângulo; letras parecidas nunca vizinhas; a palavra pequena vai numa barra cheia.
- **Verso limpo:** nome grande, tipo pequeno na cor de destaque, descrição discreta. Um desenho bem apagado atrás de cada item ajuda a achar.
- **Preço:** número grande e porção pequena. Tirar o cifrão é costume de restaurante caro; em promoção e delivery, mantenha o R$.
- O fundo precisa fazer sentido: fogo sobre madeira parece incêndio, sobre metal parece churrasqueira.

**Arte de pizzaria (PSD Flyer IA):** três cores tiradas do próprio tema, e tudo o que entra (fundo, roupa, folhas soltas) puxa para elas. A pizza vem na frente, maior que a pessoa. Se a fatia da mão e a pizza da mesa forem diferentes, dá para notar: use a mesma, sempre a do cliente. Folha e tomate soltos ganham desfoques diferentes, para dar profundidade. Erro a evitar: preço, título e contato pequenos.

**Produto em movimento (Nour Art):** produto inclinado no ar, com a sombra solta embaixo. Faísca, fumaça e ingredientes seguem **a mesma direção** e apontam para ele. A sombra acompanha a forma da garrafa, com um fio de luz refletida na borda escura. Fundo quente com um toque da cor oposta no rótulo faz o produto saltar.

**Bebida gelada e fruta (Nour Art):**
- **Sombra com cor:** do amarelo, passe pelo laranja e pelo vermelho antes do escuro. Sombra marrom ou cinza mata o suco.
- **Parte mais escura** um pouco para dentro da borda; na borda mesmo, um fio de luz refletida.
- **Gotas com volume:** duas cópias da mesma foto de gotas, uma em Multiply só com os escuros e outra em Screen só com os brilhos. Apague perto da borda da garrafa.
- **Fundo na cor oposta** à do produto (suco laranja, fundo verde-azulado), mais escuro nos cantos.
- Cada fruta encostada na garrafa faz sombra de contato nela.

## 9. Cara de amador: recuse
- Contorno claro em volta do recorte (sobra da foto antiga). Traço branco grosso, de adesivo, em thumbnail é escolha de estilo; fio claro sem querer é defeito.
- Luz da pessoa vindo de um lado e a do fundo de outro.
- Pessoa sem sombra ou com sombra preta e dura.
- Brilho igual em todo o contorno.
- Nitidez e saturação no máximo.
- Tudo grande, tudo no centro, tudo gritando.
- Fundo liso de computador atrás de foto real, sem grão nenhum.
- Elemento duplicado e só espelhado.

- Margem apertada, texto colado na borda.
- Vermelho, amarelo ou azul puros espalhados em tudo. Prefira tons profundos e **um** destaque forte.
- Sombra preta padrão do programa (use cinza ou a cor da cena, de 30 a 50%).
- Vários efeitos somados porque o programa tem.

**Composição que resolve quase tudo:** monte primeiro em preto, branco e cinza, sem foto. Se funciona assim, a foto só melhora. Assunto e vazio em 1/3 e 2/3, nunca metade a metade. Tudo na grade e **um** elemento saindo dela.

**Grade modular (Typefool):** 4 colunas por 8 linhas, vão igual nos dois sentidos e margem três vezes maior que o vão, com mais folga embaixo para o rodapé. Cada foto ou texto ocupa blocos inteiros. Rabisque várias opções pequenas em cima da grade antes de montar. Na dúvida, foto maior e texto menor.

**Estilo suíço (Kittl):** a letra é a imagem. Fonte sem serifa enorme, tudo na grade, peso jogado para um lado, preto, branco e **uma** cor. Foto só se for muito boa. Pergunte de cada elemento: soma ou tira? É o caminho mais seguro quando o cliente não tem foto que preste.

**Vazio com função (Dans Le Gris):** o espaço em volta aponta para o assunto e dá peso a ele. Antes de encher um canto, pergunte se o vazio já trabalha. No melhor caso ele forma uma segunda imagem, como a colher dentro da ponta da caneta. Funciona com forma simples e poucas cores.

**Cor em proporção (The Futur Academy):** 60% cor principal, 30% neutros, 10% destaque. Comece com duas cores e dois neutros. Se a arte funciona em tons de cinza, funciona em cor; vermelho sobre verde do mesmo brilho some.

**Série de posts (GraphiqVibe):** antes de abrir o programa, junte cores, fontes, formas e texturas da marca, escreva o texto de cada post e rabisque os nove quadros lado a lado. Mesma margem e mesmo tamanho de título em todos; o elemento se repete, a posição muda.

**Projeto com várias peças (Jesse Nyberg):** aprove **uma** peça principal antes de abrir as outras. Dela saem as regras do resto: duas fontes, um tipo de moldura e uma cor forte. No lugar de preto e branco puros, use um creme e a versão bem escura da cor principal. Fotos de origens diferentes recebem a mesma cor e a mesma textura. Pergunte ao cliente que símbolo é dele: no exemplo, a melhor ideia veio daí.

**Série de negócio local (Alisson Pawilak):** pegue um sinal que todo mundo reconhece do ramo (a listra da barbearia, a toalha xadrez da pizzaria) e repita **fino**, no mesmo canto, em todos os posts. Três pautas que servem a quase todos:
- **Agendamento:** a cadeira vazia esperando o cliente, com o WhatsApp.
- **Oferta:** serviço e preço grande.
- **Avaliação no Google:** só a nota verdadeira, conferida no dia, e o caminho para avaliar.

**Carrossel que faz arrastar (GraphiqVibe):** cinco telas, uma tarefa em cada: gancho, promessa, explicação, emoção e pedido. Desenhe todas lado a lado. Uma foto **cortada na borda continua na tela seguinte**. Alterne a cor do fundo e mantenha grade e fontes. Se um lado pesa, ponha um pedaço menor da mesma foto no canto oposto. Na última, um pedido só, com espaço em volta.

**Data comemorativa delicada (PSD Flyer IA):** fundo claro, flores só nos cantos, em tamanhos diferentes e um pouco desfocadas. Flor de fundo branco entra em Multiply, sem recorte. Para a cor do título, amplie um pedaço da própria flor, desfoque muito e prenda dentro das letras: tudo combina. Cuidado: tom claro sobre fundo claro some. Confira data e frase no celular.

**Card político (Acesso Designer):** nome bem maior que o cargo, número dentro de um bloco próprio com a cor de destaque, faixa embaixo segurando o texto. Com três pessoas, a principal na frente e maior, as outras duas na mesma altura. Bandeira só como fundo, bem desfocada. Junte só quem é mesmo da chapa e autorizou.

**Santinho impresso (Alisson Pawilak):** 7 × 10 cm, 300 dpi, CMYK.
- Frente: foto, nome forte e cada algarismo do número dentro de um quadrado branco.
- Verso: colinha com foto, nome e número de cada cargo, na ordem da urna.
- Letra nunca abaixo de 8 pontos e texto longe da borda. Converta as fontes em curvas e mande em PDF/X.
- A aula não cobre, mas confira: 3 mm de sangria com a gráfica, e os dados obrigatórios do impresso (CNPJ ou CPF, tiragem, vice, partido) com o jurídico da campanha.

**Post de imóvel (Gabriel Juste):** pessoa recortada, título em bloco sobre uma placa e a foto da casa bem fraca dentro das faixas do fundo. Uma letra do título, gigante e quase apagada, vira elemento de fundo. Mostre imóvel do padrão que o público compra. Junte ideias de várias referências, nunca o layout de uma só, e use foto autorizada.

**Área segura no feed:** arte de 1080 × 1350. Aulas antigas mandam caber no quadrado do meio; a grade do perfil hoje é mais alta que larga e corta um pouco **as laterais**. Deixe pelo menos 60 px livres de cada lado e confira no celular.

**Arte que vende (Satori Graphics):** entrada (frase curta, maior contraste), prova logo ao lado (número ou imagem concreta) e ação isolada, com espaço em volta e uma cor só dela. É o lugar do nosso link.

**Título 3D de thumbnail (iGust):** perto de oito cópias da palavra, cada uma 1 px para o lado e para baixo e um pouco mais escura. Depois, sombra preta de um lado e fio branco do outro. Fundo desfocado **e** escurecido. Combina com jogos e tecnologia; na marca do Lindson, prefira a letra chapada. Teste no tamanho da lista do YouTube, no fundo claro e no escuro.

**Arte que circula (Carlo Productions):** uma história e uma foto. Pele em P&B e só a roupa em cor, um símbolo aceso atrás e poucas palavras.

## 10. No nosso jeito de produzir (HTML/Python, sem Photoshop)
As equipes geram arte por HTML fotografado e Python. O efeito equivalente (adaptação nossa, ainda **a testar** peça por peça):

| Photoshop | HTML/CSS ou Python |
|---|---|
| Screen, Multiply, Soft Light, Color | `mix-blend-mode` |
| Máscara | `mask-image` com PNG ou degradê |
| Brilho em 3 camadas | três `radial-gradient` em Screen |
| Luz de contorno | cópia do recorte na cor da luz, desfocada e mascarada num lado só |
| Bloom | cópia da arte com `blur`, Screen a 40% |
| Sombra de base | elipse com `blur` em Multiply |
| Igualar brilho e cor | Curves por canal com Pillow/NumPy, antes do HTML |
| Grão | ruído em PNG por cima, em Overlay, bem fraco |
| Encolher a borda | erosão de 1 a 2 px no canal alfa |
| Sombra da pessoa na letra | cópia preta do recorte, deslocada e com `blur`, mascarada pela letra |
| Mapa de cores (ouro, duotone) | trocar cada cinza por uma cor com Pillow (`ImageOps.colorize`) ou NumPy |
| Meio-tom | padrão de pontos somado à foto em cinza e corte seco no meio |
| Foto em 4 tons com papéis | quatro faixas de cinza com NumPy; cada faixa vira máscara de uma textura |
| Proteger a pele na cor | máscara a partir do canal vermelho com Pillow |
| Vidro transparente | duas cópias do recorte, uma em `multiply` e outra em `screen` |
| Borda no foco do fundo | cópia do recorte com `blur` de 1 a 3 px, mascarada só na beirada |
| Tinta entrando no papel | `feDisplacementMap` do SVG, valor de 2 a 5 |
| Raios de luz | média de várias cópias ampliadas a partir do ponto de luz (Pillow/NumPy), em Screen |
| Neon | miolo branco com três ou quatro `drop-shadow` na cor, do curto ao longo |
| Duas luzes | duas cópias coloridas com `ImageOps.colorize`, cada uma com máscara em degradê de um lado |
| Arte em sacola ou caixa | a mesma arte duas vezes: `multiply`, e `screen` com máscara tirada das partes claras da foto |
| Papel rasgado | PNG de papel escaneado com `drop-shadow`, e `mask-image` na foto de baixo |
| Vidro canelado | tiras verticais da foto, cada uma comprimida ou deslocada (NumPy), com ruído; faixa nítida por cima |
| Rastro de velocidade | média de várias cópias deslocadas na mesma direção (NumPy), com máscara no rosto e na marca |
| Ampliar foto pequena | Pillow com `LANCZOS` e depois `UnsharpMask` fraco |
| Logo na dobra do tecido | deslocar cada ponto pelo cinza da foto desfocada (NumPy) e aplicar em `multiply` |
| Grade modular | `display: grid` com 4 colunas, 8 linhas e `gap` fixo |
| Foto que atravessa o carrossel | uma página larga (5 × 1080 px) fotografada inteira e cortada em cinco |
| Blend If | transparência calculada pelo brilho de cada ponto, com passagem macia (NumPy) |
| Espaço entre letras | `letter-spacing: -0.025em` no título e um `span` com margem negativa nos pares ruins |
| Dupla exposição | segunda foto com `mix-blend-mode: screen` sobre a silhueta |
| Dia virando noite | duas versões da foto empilhadas; a quente com `mask-image` de `radial-gradient` em cada lâmpada |
| Papel e fotocópia | textura escaneada em `mix-blend-mode: darken` |
| Chão molhado | cópia da cena com `transform: scaleY(-1)`, `blur(4px)` e `color-dodge`, com máscara de ruído achatado |
| Chuva | três PNGs de ruído borrado na mesma direção (NumPy), em `screen` |
| Tinta fora de registro | cada cor num SVG ou camada, uma com `translate` de 2 a 4 px, em `multiply` |
| Título com a cor da foto | pedaço da foto desfocado como `background-image` com `background-clip: text` |
| Recorte de tesoura | `clip-path: polygon()` na foto, a mesma forma maior e clara atrás e `drop-shadow` |
| Produto branco colorido | cor chapada em `multiply`, com `mask-image` do recorte do produto |
| Bloco de palavras | linhas de texto ajustadas à mesma largura (medir com JavaScript), repetidas atrás do produto |
| Tirar o fio claro | espalhar a cor de dentro para a beirada antes de aplicar o alfa (NumPy/OpenCV) |
| Retrato em quatro cores | `cv2.bilateralFilter` ou `medianBlur` repetido, cortes em três níveis de cinza e uma cor para cada faixa (NumPy) |
| Fundo desfocado sem aura | `cv2.inpaint` no lugar da pessoa, `blur` no fundo e o recorte nítido por cima |
| Fotocópia puxada | média horizontal longa (NumPy) com máscara no centro e `repeating-linear-gradient` para as linhas |
| Título 3D | vários `text-shadow` de 1 em 1 px, cada um mais escuro |
| Palavra atravessada | o mesmo texto duas vezes: cheio atrás e só com `-webkit-text-stroke` na frente |
| Listra que se repete | `repeating-linear-gradient` inclinado, numa faixa de 20 a 30 px |
| Gotas com volume | a foto das gotas em `multiply` (só escuros) e em `screen` (só brilhos) |

**Na marca do Lindson (preto e amarelo):** fundo preto com brilho amarelo em 3 camadas atrás dele; contorno amarelo de um lado só; manchete pesada passando por trás do ombro; link na placa amarela, sempre em evidência; grão leve em tudo. Pele natural: o amarelo fica na borda, nunca no rosto inteiro.

## 11. Antes de dizer "pronto"
- [ ] Vi a arte pequena: a ordem de leitura está certa?
- [ ] Vi em preto e branco: pessoa e fundo têm o mesmo brilho?
- [ ] Dei zoom no cabelo, nas mãos e nos ombros?
- [ ] A luz vem de um lado só?
- [ ] Tem sombra onde encosta?
- [ ] Objeto em cenário: o ponto de fuga cai no horizonte do fundo?
- [ ] A borda do recorte tem o mesmo foco do fundo?
- [ ] Fundo desfocado: sobrou alguma aura em volta da pessoa?
- [ ] Usou IA no encaixe: rótulo, logo e cor do produto continuam iguais aos de verdade?
- [ ] O grão cobre foto, fundo e texto por igual?
- [ ] Link e texto legíveis no celular?
- [ ] Nenhuma cena falsa com pessoa real?
- [ ] A pessoa faz sombra na letra que passa atrás dela?
- [ ] A cor da luz aparece também no fundo, e não só na pessoa?
- [ ] Comida: o branco está branco e o produto é o mesmo que o cliente entrega?
- [ ] Comida: preço, contato e marca estão na arte e dá para ler no celular?
- [ ] Nota, preço e oferta são verdadeiros e foram conferidos hoje?
- [ ] Desfoquei o título: algum buraco ou aperto entre as letras?
- [ ] Mockup: a arte tem sombra **e** brilho do material?
- [ ] Impresso: letra de 8 pontos ou mais, sangria e fontes em curvas?
- [ ] Tem margem confortável e um só destaque de cor?
