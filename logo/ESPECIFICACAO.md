# Logo Celer · especificação

Este documento descreve o logo da Celer Soluções e Tecnologia como ele é desenhado. O desenho segue a proposta 1, "Fiel ao modelo", feita a partir das imagens de referência desta pasta. Todos os SVGs saem de [gerador/celer.py](gerador/celer.py), e as medidas abaixo são as que estão no código. Para mudar o logo, mude o gerador e gere de novo. Não edite os SVGs à mão.

## 1. Princípios

- **Geometria pura, sem conversão.** Símbolo, rastros, lâmina, letras de CELER, barra e divisória são retas e arcos de elipse. Cada peça é desenhada em pé e depois inclinada. Nada vem de imagem, de traçado automático nem de outro SVG.
- **Um só itálico.** Todas as peças inclinadas usam 12°, pela mesma conta: x' = x + (base − y) · tan 12°. A conta é afim, então retas continuam retas e as curvas continuam exatas.
- **Horizontais exatas.** Topo e pé das letras, da lâmina, dos braços do C e da barra são retas horizontais, sem curva de compensação. No navegador, essas bordas saem como uma linha nítida de pixels.
- **Só a assinatura vem de fonte.** SOLUÇÕES E TECNOLOGIA usa a Montserrat SemiBold, convertida em contorno dentro do SVG. Os arquivos não dependem de fonte instalada.
- **Fundo transparente**, `viewBox` com largura e altura próprias, `role="img"` e `<title>` em todos os arquivos.

### Por que não serrilha

A versão anterior passou por três conversões: imagem, traçado e fontes. Mesmo sem deformar o contorno, ela tinha detalhes que se desfazem em pixels no tamanho de uso.

| Causa | O que mudou |
|---|---|
| Assinatura Medium, fina e pequena, que se desfazia em pixels | SemiBold, com maiúscula de 12 unidades no lugar de 10,5 |
| Curvas de compensação no topo e no pé das letras da fonte Saira, que criam degraus rasos | Letras desenhadas aqui, com topo e pé retos |
| Ângulos de itálico levemente diferentes entre símbolo e letras | 12° em tudo |
| Distância entre os rastros e o C variando de rastro para rastro | Mesma folga de 8,8 em todos |

Toda borda inclinada mostra pixels de transição na tela comum (1×). Isso é o antisserrilhado do navegador, e não um defeito do desenho. Em telas de alta densidade (2×), essas transições somem.

## 2. Cores

| Nome | Hex | Uso |
|---|---|---|
| Laranja | `#F27405` | lâmina, listras do primeiro E, rastros, barra cheia, fundo do ícone laranja e do favicon |
| Marrom | `#20140C` | C, letras, barra e divisória no fundo claro; fundo do ícone escuro e do painel do login |
| Creme | `#FDF4ED` | C, letras, barra e divisória no fundo escuro |
| Branco | `#FFFFFF` | tudo, na versão para fundo laranja ou foto |

| Tema | C, letras, assinatura, barra, divisória | Lâmina, listras, rastros, barra cheia |
|---|---|---|
| claro | marrom | laranja |
| escuro | creme | laranja |
| branco | branco | branco |

**Degradê dos rastros:** linear, da direita para a esquerda, na caixa de cada rastro. A opacidade é 1 na ponta junto ao C, 0,85 a 45% do comprimento e 0 na ponta solta. Cada arquivo tem o seu id (`<arquivo>-rastro`), para dois logos na mesma página não trocarem cores.

## 3. Medidas

Unidade: o símbolo tem 100 de altura. Coordenadas com y para baixo. As peças são desenhadas em pé e inclinadas com a linha base no pé de cada uma: y = 100 para o símbolo e o pé das letras para CELER.

### 3.1 Símbolo

**C**, com centro das elipses em (31,75; 50):

| Parte | Medida |
|---|---|
| Contorno externo | meia elipse esquerda, raios 53 × 50 |
| Miolo | meia elipse esquerda, raios 31 × 28 |
| Espessura | 22 na horizontal e na vertical |
| Braço de cima | reto de x 31,75 a 92,25 em y 0. Ponta arredondada (quadrática até 94,64; 3,74) e curva por baixo até (66,74; 22) |
| Braço de baixo | reto de x 31,75 a 76,23 em y 78. Ponta arredondada (até 78,56; 81,73) e curva até (54; 100) |

**Lâmina:** faixa de y 39 a 63, com altura 24. Topo reto de x 52,25 a 112,25. A ponta direita é arredondada e desce em curva até (88,75; 63). O pé é reto até x 34,25. O lado esquerdo é chanfrado, de (32,64; 60,48) a (46,85; 41,52), com cantos arredondados (quadráticas de 3,5).

**Rastros:** quatro faixas que afinam até uma ponta reta. A ponta junto ao C segue uma elipse com o mesmo centro do C, de raios 61,8 × 58,8: o contorno externo com folga de 8,8.

| Rastro | Faixa junto ao C (y) | Ponta solta, em pé (x; y de cima a y de baixo) |
|---|---|---|
| 1 | 0 a 11 | −95,7; 3,8 a 7,0 |
| 2 | 21 a 33,5 | −123,07; 25,2 a 29,2 |
| 3 | 43,5 a 57 | −141,66; 48,0 a 52,6 |
| 4 | 67 a 79,5 | −109,3; 71,2 a 75,2 |

No ícone, os rastros têm 60% do comprimento: a ponta solta anda em direção ao C.

### 3.2 CELER

Letras geométricas, em pé, com estas medidas:

| Medida | Valor |
|---|---|
| Altura das maiúsculas | 52 |
| Haste (traço vertical) | 17 |
| Barra (traço horizontal) | 12 |

| Letra | Largura | Posição x na linha base | Desenho |
|---|---|---|---|
| C | 42,2 | 0 | Canto externo de cima: elipse 26 × 26. Canto externo de baixo, mais achatado: elipse 25 × 13. Cantos internos: elipses 13 × 14 em cima e 12 × 5,5 embaixo. Terminais cortados na vertical em x 42,2 |
| E (listras) | 43,8 / 40,6 / 43,8 | 50,4 | Três listras laranja de 12,8 de altura, em y 0, 19,6 e 39,2, com cantos de raio 1,8. A do meio é mais curta |
| L | 40 | 103,2 | Haste de 17 e pé de 12 |
| E | 43,8 | 149,3 | Barras de 12 em y 0, 20 e 40. A do meio vai até x 39,3 |
| R | 49,96 | 202,1 | Bojo com canto de cima em elipse 18,5 × 10,5 e lado reto em x 48,1. Fecha numa elipse 6 × 8,4 até y 32,4. Miolo de x 17 a 31,3 e y 12 a 23, com cantos direitos de raio 4. Perna de 17,2 de largura, de (25,6; 34,1) até o pé, entre x 32,76 e 49,96 |

A palavra é inclinada 12° em torno do próprio pé.

### 3.3 Assinatura

| Item | Valor |
|---|---|
| Texto | SOLUÇÕES E TECNOLOGIA |
| Fonte | Montserrat SemiBold (peso 600), recorte em [gerador/fontes/](gerador/fontes/), licença OFL |
| Maiúscula | 12 (corpo 17,143) |
| Kerning | ligado, sem ligaturas |
| Espaçamento | calculado para a tinta ocupar a largura de CELER menos 1 de cada lado. Hoje fica em 0,0536 em |
| Inclinação | nenhuma: a assinatura fica em pé |

### 3.4 Barra de carregamento

| Parte | Medida |
|---|---|
| Moldura | de y 0 a 14, cantos de raio 5, traço de 1,7. Vai de 1,4 depois do início de CELER até o fim de CELER |
| Setas (padrão) | 16 setas, de y 3,6 a 10,4: 11 cheias, na cor de destaque, e 5 vazias, na cor das letras com opacidade 0,22. Cada seta tem 16,32 de comprimento, entalhe atrás e cantos arredondados. A primeira começa 4 depois do início da moldura, e o passo divide o espaço interno em 16 |
| Opção barra lisa | de y 3,6 a 10,4, cantos de raio 3,4. Começa 4 depois do início da moldura e enche 69% do espaço interno |

### 3.5 Divisória

Retângulo de 2,4 de largura, de x 147,71 a 150,11. Vai de y 0 a 100 com a barra e de y 4 a 96 sem ela.

## 4. Montagens

| Montagem | Símbolo | CELER (topo · pé) | Assinatura (linha base) | `viewBox` |
|---|---|---|---|---|
| Com barra | x −132 a 128 | x 166,5 na linha base · y 21,5 a 73,5 | 97 | −132,985 −2 560,639 104 |
| Sem barra | igual | y 8 a 60 | 91 | igual |
| Compacto | igual, sem divisória | maiúscula 62, começa 16 depois da ponta da lâmina, y 19 a 81 | não tem | próprio |
| Ícone | rastros a 60%, largura 76,3% do lado, centrado | não tem | não tem | 0 0 344 344, cantos de 22% |
| Favicon | C e lâmina, sem rastros, centrado | não tem | não tem | 0 0 208 208, cantos de 22% |

No ícone escuro, o fundo é marrom, o C é creme e a lâmina e os rastros são laranja. No ícone laranja e no favicon, o fundo é laranja e o resto é branco.

## 5. Arquivos e uso

| Arquivo | Fundo | Onde entra |
|---|---|---|
| `celer-claro-barra.svg` | claro | capa, topo dos capítulos e encerramento da apresentação, no tema claro; "powered by" no menu e no login do celular, no tema claro |
| `celer-escuro-barra.svg` | escuro | painel do login no computador; capa, topo dos capítulos e encerramento da apresentação, no tema escuro; "powered by" no menu e no login do celular, no tema escuro |
| `celer-branco-barra.svg` | laranja ou foto | reserva |
| `celer-claro.svg` · `celer-escuro.svg` · `celer-branco.svg` | claro · escuro · laranja | documentos e impressos |
| `celer-compacto-*.svg` | claro · escuro · laranja | reserva. Nunca no "powered by" nem na apresentação |
| `celer-icone-escuro.svg` · `celer-icone-laranja.svg` | próprio | atalho na tela inicial do celular |
| `celer-favicon.svg` | próprio | aba do navegador do sistema |

O sistema usa cópias em `client/public/marca/`: os dois logos com barra e o favicon. O gerador grava essas cópias junto com os arquivos desta pasta. No `client/`, o "powered by" é o componente `PoweredBy`, que troca o logo claro pelo escuro conforme o tema.

Regras:

- **"powered by" usa sempre o logo completo com barra**, nunca o compacto nem o ícone. O texto "powered by" fica acima do logo, menor e com opacidade reduzida.
- **Tamanho mínimo:**
  - logo completo: 220 px de largura (no menu lateral, ele tem 224 px). Única exceção: 180 px no topo da apresentação no celular, para caber na linha dos botões;
  - ícone: 32 px;
  - favicon: 16 px.
  Com 220 px, a maiúscula da assinatura tem 4,7 px de altura, e abaixo disso ela deixa de ser legível. Nesse caso, use o ícone. As setas da barra só se leem uma a uma a partir de uns 400 px. Abaixo disso, elas viram uma faixa com textura.
- **Área de respiro:** a altura da lâmina (24 unidades, cerca de 4% da largura do logo) livre em volta do logo.
- **Não fazer:** esticar, mudar as cores fora dos temas, recolorir só parte do logo, trocar a fonte da assinatura, aplicar sombra ou contorno, ou usar o claro em fundo escuro e vice-versa.

## 6. Como gerar de novo

```
pip install fonttools uharfbuzz
cd apresentacao/logo/gerador
python celer.py             # grava os 12 SVGs em apresentacao/logo/, com as setas, e as cópias do sistema
python celer.py --lisa      # mesma coisa, com a barra lisa
python celer.py --saida X   # grava em outra pasta, para comparar
```

A fonte da assinatura já vem recortada (só as letras usadas, peso 600). Para trocar o texto da assinatura, gere um novo recorte da Montserrat com as letras necessárias. A Montserrat é distribuída pelo Google Fonts e pelo repositório JulietaUla/Montserrat.
