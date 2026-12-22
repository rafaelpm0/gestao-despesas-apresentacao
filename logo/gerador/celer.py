"""Gerador do logo Celer Soluções e Tecnologia.

Desenha todos os arquivos a partir da geometria descrita em ../ESPECIFICACAO.md. Símbolo, rastros,
lâmina, letras de CELER, barra e divisória são retas e arcos de elipse exatos, desenhados em pé e
inclinados 12° pela mesma conta. Nada é convertido de imagem nem de outro SVG. Só a assinatura vem
de fonte: Montserrat SemiBold, em fontes/ (licença OFL).

Uso:
    pip install fonttools uharfbuzz
    python celer.py          # grava os SVGs em apresentacao/logo/ (e as cópias do sistema)
    python celer.py --lisa   # barra lisa no lugar das setas
"""
import argparse
import math
from pathlib import Path

PASTA = Path(__file__).resolve().parent
SAIDA = PASTA.parent
# cópias usadas pelo sistema (client/), gravadas junto quando a saída é a padrão
SISTEMA = PASTA.parents[2] / "client" / "public" / "marca"
DO_SISTEMA = ("celer-claro-barra", "celer-escuro-barra", "celer-favicon")
FONTE_ASSINATURA = PASTA / "fontes" / "Montserrat-SemiBold-assinatura.ttf"

# ---------------------------------------------------------------- cores e itálico
LARANJA, MARROM, CREME, BRANCO = "#F27405", "#20140C", "#FDF4ED", "#FFFFFF"
TEMAS = {  # cor do C, das letras, da barra e da divisória; cor da lâmina, das listras e dos rastros
    "claro": (MARROM, LARANJA),
    "escuro": (CREME, LARANJA),
    "branco": (BRANCO, BRANCO),
}
K = math.tan(math.radians(12))  # itálico único para o símbolo e para as letras
TITULO = "Celer Soluções e Tecnologia"


def num(v):
    s = f"{v:.3f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


# ---------------------------------------------------------------- caminho
class Caminho:
    """Lista de comandos absolutos M, L, Q, C, Z, com transformação exata (afim)."""

    def __init__(self):
        self.seg = []
        self.pos = self.ini = (0.0, 0.0)

    def m(self, x, y):
        self.seg.append(("M", [(x, y)]))
        self.pos = self.ini = (x, y)
        return self

    def l(self, x, y):
        self.seg.append(("L", [(x, y)]))
        self.pos = (x, y)
        return self

    def q(self, x1, y1, x, y):
        self.seg.append(("Q", [(x1, y1), (x, y)]))
        self.pos = (x, y)
        return self

    def c(self, x1, y1, x2, y2, x, y):
        self.seg.append(("C", [(x1, y1), (x2, y2), (x, y)]))
        self.pos = (x, y)
        return self

    def z(self):
        self.seg.append(("Z", []))
        self.pos = self.ini
        return self

    def elipse(self, cx, cy, rx, ry, a0, a1):
        """Arco de elipse do ângulo a0 ao a1 (graus, y para baixo), em cúbicas de até 90°."""
        t0, t1 = math.radians(a0), math.radians(a1)
        ini = (cx + rx * math.cos(t0), cy + ry * math.sin(t0))
        assert math.dist(ini, self.pos) < 1e-6, (ini, self.pos)
        n = max(1, math.ceil(abs(t1 - t0) / (math.pi / 2) - 1e-9))
        dt = (t1 - t0) / n
        a = 4 / 3 * math.tan(dt / 4)
        for i in range(n):
            u, v = t0 + i * dt, t0 + (i + 1) * dt
            p0 = (cx + rx * math.cos(u), cy + ry * math.sin(u))
            p3 = (cx + rx * math.cos(v), cy + ry * math.sin(v))
            c1 = (p0[0] - a * rx * math.sin(u), p0[1] + a * ry * math.cos(u))
            c2 = (p3[0] + a * rx * math.sin(v), p3[1] - a * ry * math.cos(v))
            self.c(*c1, *c2, *p3)
        return self

    def retangulo(self, x0, y0, x1, y1, r):
        """Retângulo com os quatro cantos arredondados (raio r)."""
        self.m(x0 + r, y0).l(x1 - r, y0).elipse(x1 - r, y0 + r, r, r, 270, 360)
        self.l(x1, y1 - r).elipse(x1 - r, y1 - r, r, r, 0, 90)
        self.l(x0 + r, y1).elipse(x0 + r, y1 - r, r, r, 90, 180)
        self.l(x0, y0 + r).elipse(x0 + r, y0 + r, r, r, 180, 270)
        return self.z()

    def juntar(self, outro):
        self.seg += outro.seg
        return self

    def mapa(self, f):
        novo = Caminho()
        novo.seg = [(cmd, [f(x, y) for x, y in pts]) for cmd, pts in self.seg]
        return novo

    def italico(self, base):
        """Inclina 12° para a direita; a linha base (y = base) não se move."""
        return self.mapa(lambda x, y: (x + (base - y) * K, y))

    def mover(self, dx, dy, s=1.0):
        return self.mapa(lambda x, y: (x * s + dx, y * s + dy))

    def pontos(self):
        """Pontos da própria curva (para medir a caixa sem contar os pontos de controle)."""
        out, pos = [], (0, 0)
        for cmd, pts in self.seg:
            if cmd in ("M", "L"):
                pos = pts[0]
                out.append(pos)
            elif cmd in ("Q", "C"):
                ctrl = [pos] + pts
                for i in range(1, 17):
                    t = i / 16
                    out.append(_bezier(ctrl, t))
                pos = pts[-1]
        return out

    def caixa(self):
        p = self.pontos()
        xs, ys = [a for a, _ in p], [b for _, b in p]
        return min(xs), min(ys), max(xs), max(ys)

    def d(self):
        partes = []
        for cmd, pts in self.seg:
            partes.append(cmd + " ".join(f"{num(x)} {num(y)}" for x, y in pts))
        return "".join(partes)


def _bezier(ctrl, t):
    while len(ctrl) > 1:
        ctrl = [((1 - t) * a[0] + t * b[0], (1 - t) * a[1] + t * b[1]) for a, b in zip(ctrl, ctrl[1:])]
    return ctrl[0]


def caixa_de(*caminhos):
    cs = [c.caixa() for c in caminhos]
    return min(c[0] for c in cs), min(c[1] for c in cs), max(c[2] for c in cs), max(c[3] for c in cs)


# ---------------------------------------------------------------- símbolo (em pé; altura 100)
CX, CY = 31.75, 50  # centro das elipses do C
EXTERNA, INTERNA = (53, 50), (31, 28)  # traço de 22 na horizontal e na vertical
FOLGA = 8.8  # distância entre o fim dos rastros e o contorno do C
RASTROS = [  # faixa no fim (y de cima, y de baixo); ponta (x, y de cima, y de baixo)
    (0, 11, -95.7, 3.8, 7.0),
    (21, 33.5, -123.07, 25.2, 29.2),
    (43.5, 57, -141.66, 48.0, 52.6),
    (67, 79.5, -109.3, 71.2, 75.2),
]


def simbolo_c():
    p = Caminho().m(CX, 0).l(92.25, 0)
    p.q(96.75, 0, 94.64, 3.74)  # ponta de cima, arredondada
    p.c(88.21, 14.01, 77.47, 22, 66.74, 22)  # curva da ponta até a borda interna
    p.l(CX, 22)
    p.elipse(CX, CY, *INTERNA, 270, 90)  # miolo, pela esquerda
    p.l(76.23, 78)
    p.q(80.73, 78, 78.56, 81.73)  # ponta de baixo, arredondada
    p.c(72.65, 91.36, 64.64, 100, 54, 100)
    p.l(CX, 100)
    p.elipse(CX, CY, *EXTERNA, 90, 270)  # contorno externo, pela esquerda
    return p.z()


def lamina():
    p = Caminho().m(52.25, 39).l(112.25, 39)
    p.q(116.75, 39, 114.74, 42.81)
    p.c(108.79, 53.41, 100.37, 63, 88.75, 63)
    p.l(34.25, 63).q(30.75, 63, 32.64, 60.48)
    p.l(46.85, 41.52).q(48.75, 39, 52.25, 39)
    return p.z()


def rastro(yc, yb, xp, ypc, ypb, encurta=1.0):
    """Faixa que termina numa elipse paralela ao C e afina até a ponta reta."""
    rx, ry = EXTERNA[0] + FOLGA, EXTERNA[1] + FOLGA

    def ang(y):
        return 180 - math.degrees(math.asin((y - CY) / ry))

    ta, tb = ang(yc), ang(yb)
    ini = (CX + rx * math.cos(math.radians(ta)), yc)
    fim_x = CX + rx * math.cos(math.radians(tb))
    xp = fim_x + (xp - fim_x) * encurta
    p = Caminho().m(*ini).elipse(CX, CY, rx, ry, ta, tb)
    return p.l(xp, ypb).l(xp, ypc).z()


def simbolo(encurta=1.0, com_rastros=True):
    """Peças do símbolo já inclinadas (linha base no pé do C, y = 100)."""
    pecas = {"c": simbolo_c().italico(100), "lamina": lamina().italico(100)}
    pecas["rastros"] = [rastro(*r, encurta=encurta).italico(100) for r in RASTROS] if com_rastros else []
    return pecas


# ---------------------------------------------------------------- letras de CELER (em pé; maiúscula 52)
ALTURA = 52  # altura das maiúsculas
HASTE, BARRA = 17, 12  # traço vertical e horizontal
POSICAO = {"c": 0, "listras": 50.4, "l": 103.2, "e": 149.3, "r": 202.1}  # x de cada letra na linha base


def letra_c():
    w = 42.2
    p = Caminho().m(w, 0).l(26, 0)
    p.elipse(26, 26, 26, 26, 270, 180)  # canto externo de cima
    p.l(0, 39)
    p.elipse(25, 39, 25, 13, 180, 90)  # canto externo de baixo, mais achatado
    p.l(w, ALTURA).l(w, ALTURA - BARRA).l(29, ALTURA - BARRA)
    p.elipse(29, 34.5, 12, 5.5, 90, 180)  # canto interno de baixo
    p.l(HASTE, 26)
    p.elipse(30, 26, 13, 14, 180, 270)  # canto interno de cima
    return p.l(w, BARRA).z()


def letra_l():
    return Caminho().m(0, 0).l(HASTE, 0).l(HASTE, 40).l(40, 40).l(40, ALTURA).l(0, ALTURA).z()


def letra_e():
    p = Caminho().m(0, 0).l(43.8, 0).l(43.8, BARRA).l(HASTE, BARRA).l(HASTE, 20)
    p.l(39.3, 20).l(39.3, 32).l(HASTE, 32).l(HASTE, 40).l(43.8, 40).l(43.8, ALTURA)
    return p.l(0, ALTURA).z()


def letra_r():
    p = Caminho().m(0, 0).l(29.6, 0)
    p.elipse(29.6, 10.5, 18.5, 10.5, 270, 360)  # canto de cima do bojo
    p.l(48.1, 24)
    p.elipse(42.1, 24, 6, 8.4, 0, 90)  # fim do bojo, onde nasce a perna
    p.l(49.96, ALTURA).l(32.76, ALTURA).l(25.6, 34.1)  # perna (inclinação 0,4, largura 17,2)
    p.l(HASTE, 34.1).l(HASTE, ALTURA).l(0, ALTURA).z()
    miolo = Caminho().m(HASTE, 12).l(27.3, 12).elipse(27.3, 16, 4, 4, 270, 360)
    miolo.l(31.3, 19).elipse(27.3, 19, 4, 4, 0, 90).l(HASTE, 23).z()
    return p.juntar(miolo)


def listras():
    p = Caminho()
    for y0, y1, w in ((0, 12.8, 43.8), (19.6, 32.4, 40.6), (39.2, 52, 43.8)):
        p.retangulo(0, y0, w, y1, 1.8)
    return p


def palavra(x0, topo, escala=1.0):
    """CELER inclinado: letras (marrom/creme) e listras do primeiro E (laranja)."""
    base = topo + ALTURA * escala

    def pos(c, chave):
        return c.mover(x0 + POSICAO[chave] * escala, topo, escala).italico(base)

    letras = Caminho()
    for chave, fn in (("c", letra_c), ("l", letra_l), ("e", letra_e), ("r", letra_r)):
        letras.juntar(pos(fn(), chave))
    return letras, pos(listras(), "listras")


# ---------------------------------------------------------------- assinatura (fonte)
class _CanetaCaminho:
    """Caneta do fontTools que escreve num Caminho (com os pontos implícitos das quadráticas)."""

    def __new__(cls, glyphset, caminho):
        from fontTools.pens.basePen import BasePen

        class Caneta(BasePen):
            def _moveTo(self, p):
                caminho.m(*p)

            def _lineTo(self, p):
                caminho.l(*p)

            def _qCurveToOne(self, p1, p2):
                caminho.q(*p1, *p2)

            def _curveToOne(self, p1, p2, p3):
                caminho.c(*p1, *p2, *p3)

            def _closePath(self):
                caminho.z()

        return Caneta(glyphset)


def assinatura(x0, x1, base, maiuscula=12.0, texto="SOLUÇÕES E TECNOLOGIA"):
    """Montserrat SemiBold com a maiúscula indicada, espaçada para ocupar de x0 a x1."""
    import uharfbuzz as hb
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont

    dados = FONTE_ASSINATURA.read_bytes()
    fonte = TTFont(FONTE_ASSINATURA)
    upm = fonte["head"].unitsPerEm
    tam = maiuscula / (fonte["OS/2"].sCapHeight / upm)
    esc = tam / upm
    buf = hb.Buffer()
    buf.add_str(texto)
    buf.guess_segment_properties()
    hb.shape(hb.Font(hb.Face(dados)), buf, {"kern": True, "liga": False})
    gs, ordem = fonte.getGlyphSet(), fonte.getGlyphOrder()

    def desenhar(espaco, dx=0.0):
        c = Caminho()
        avanco = 0
        n = len(buf.glyph_infos)
        for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
            t = (esc, 0, 0, -esc, dx + (avanco + pos.x_offset) * esc, base - pos.y_offset * esc)
            gs[ordem[info.codepoint]].draw(TransformPen(_CanetaCaminho(gs, c), t))
            avanco += pos.x_advance + (espaco * upm if i < n - 1 else 0)
        return c

    # a largura da tinta é linear no espaçamento: duas medidas bastam
    a0, _, b0, _ = desenhar(0.0).caixa()
    a1, _, b1, _ = desenhar(0.1).caixa()
    espaco = (x1 - x0 - (b0 - a0)) / (((b1 - a1) - (b0 - a0)) / 0.1)
    a, _, _, _ = desenhar(espaco).caixa()
    return desenhar(espaco, x0 - a), espaco, tam


# ---------------------------------------------------------------- barra
def barra(x0, x1, setas=True):
    """Moldura de cantos arredondados; dentro, as setas (padrão) ou a barra lisa."""
    moldura = Caminho().retangulo(x0, 0, x1, 14, 5).retangulo(x0 + 1.7, 1.7, x1 - 1.7, 12.3, 3.3)
    ini, fim = x0 + 4, x1 - 4
    if not setas:
        corte = ini + 0.69 * (fim - ini)
        return moldura, Caminho().retangulo(ini, 3.6, corte, 10.4, 3.4), None
    passo = (fim - ini - 1) / 16
    cheias, vazias = Caminho(), Caminho()
    for i in range(16):
        x = ini + i * passo
        alvo = cheias if i < 11 else vazias
        alvo.m(x + 1.1, 3.6).l(x + 11.82, 3.6).q(x + 12.92, 3.6, x + 13.7, 4.38)
        alvo.l(x + 15.54, 6.22).q(x + 16.32, 7, x + 15.54, 7.78).l(x + 13.7, 9.62)
        alvo.q(x + 12.92, 10.4, x + 11.82, 10.4).l(x + 1.1, 10.4).q(x, 10.4, x + 0.78, 9.62)
        alvo.l(x + 2.76, 7.64).q(x + 3.4, 7, x + 2.76, 6.36).l(x + 0.78, 4.38).q(x, 3.6, x + 1.1, 3.6).z()
    return moldura, cheias, vazias


# ---------------------------------------------------------------- montagem
def degrade(id_, cor):
    return (f'<linearGradient id="{id_}" x1="1" y1="0" x2="0" y2="0">'
            f'<stop offset="0" stop-color="{cor}"/><stop offset=".45" stop-color="{cor}" stop-opacity=".85"/>'
            f'<stop offset="1" stop-color="{cor}" stop-opacity="0"/></linearGradient>')


def svg(caixa, corpo, defs=""):
    x0, y0, x1, y1 = caixa
    w, h = x1 - x0, y1 - y0
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{num(x0)} {num(y0)} {num(w)} {num(h)}" '
            f'width="{num(w)}" height="{num(h)}" role="img" aria-label="{TITULO}">'
            f"<title>{TITULO}</title>{'<defs>' + defs + '</defs>' if defs else ''}{corpo}</svg>")


def caminho_svg(c, cor, extra=""):
    return f'<path d="{c.d()}" fill="{cor}"{extra}/>'


def pecas_simbolo(nome, tema, encurta=1.0, com_rastros=True):
    cor, destaque = TEMAS[tema]
    s = simbolo(encurta, com_rastros)
    id_ = f"{nome}-rastro"
    corpo = [caminho_svg(s["c"], cor), caminho_svg(s["lamina"], destaque)]
    corpo += [caminho_svg(r, f"url(#{id_})") for r in s["rastros"]]
    defs = degrade(id_, destaque) if com_rastros else ""
    return s, corpo, defs


def logo(nome, tema, com_barra, setas=True):
    """Logo horizontal: símbolo | CELER sobre a assinatura (e a barra, se houver)."""
    cor, destaque = TEMAS[tema]
    s, corpo, defs = pecas_simbolo(nome, tema)
    topo = 21.5 if com_barra else 8
    letras, faixas = palavra(166.5, topo)
    a, _, b, _ = caixa_de(letras, faixas)
    linha, _, _ = assinatura(a + 1, b - 1, 97 if com_barra else 91)
    divisoria = Caminho().m(147.71, 0 if com_barra else 4).l(150.11, 0 if com_barra else 4)
    divisoria.l(150.11, 100 if com_barra else 96).l(147.71, 100 if com_barra else 96).z()
    corpo += [caminho_svg(divisoria, cor)]
    if com_barra:
        moldura, cheia, vazia = barra(a + 1.4, b, setas)
        corpo += [caminho_svg(moldura, cor, ' fill-rule="evenodd"'), caminho_svg(cheia, destaque)]
        if vazia:
            corpo.append(caminho_svg(vazia, cor, ' fill-opacity=".22"'))
    corpo += [caminho_svg(letras, cor, ' fill-rule="evenodd"'), caminho_svg(faixas, destaque),
              caminho_svg(linha, cor)]
    x0 = min(caixa_de(*s["rastros"])[0], 0) - 1.4
    return svg((x0, -2, b + 2, 102), "".join(corpo), defs)


def compacto(nome, tema):
    """Símbolo e CELER maior, sem assinatura nem divisória."""
    cor, destaque = TEMAS[tema]
    s, corpo, defs = pecas_simbolo(nome, tema)
    esc = 62 / ALTURA
    letras, faixas = palavra(0, 19, esc)
    a = caixa_de(letras, faixas)[0]
    letras, faixas = palavra(145.71 - a, 19, esc)  # 16 depois da ponta da lâmina
    b = caixa_de(letras, faixas)[2]
    corpo += [caminho_svg(letras, cor, ' fill-rule="evenodd"'), caminho_svg(faixas, destaque)]
    x0 = caixa_de(*s["rastros"])[0] - 1.4
    return svg((x0, -2, b + 2, 102), "".join(corpo), defs)


def icone(nome, tema):
    """Quadrado de cantos arredondados com o símbolo de rastros curtos (60%)."""
    lado = 344
    fundo, cor, destaque = (MARROM, CREME, LARANJA) if tema == "escuro" else (LARANJA, BRANCO, BRANCO)
    s = simbolo(encurta=0.6)
    x0, y0, x1, y1 = caixa_de(s["c"], s["lamina"], *s["rastros"])
    esc = 0.763 * lado / (x1 - x0)
    dx, dy = lado / 2 - (x0 + x1) / 2 * esc, lado / 2 - (y0 + y1) / 2 * esc
    id_ = f"{nome}-rastro"
    corpo = [f'<rect width="{lado}" height="{lado}" rx="{num(lado * 0.22)}" fill="{fundo}"/>',
             caminho_svg(s["c"].mover(dx, dy, esc), cor), caminho_svg(s["lamina"].mover(dx, dy, esc), destaque)]
    corpo += [caminho_svg(r.mover(dx, dy, esc), f"url(#{id_})") for r in s["rastros"]]
    return svg((0, 0, lado, lado), "".join(corpo), degrade(id_, destaque))


def favicon():
    """Aba do navegador: C e lâmina brancos, sem rastros, no quadrado laranja."""
    lado = 208
    s = simbolo(com_rastros=False)
    x0, y0, x1, y1 = caixa_de(s["c"], s["lamina"])
    dx, dy = lado / 2 - (x0 + x1) / 2, lado / 2 - (y0 + y1) / 2
    corpo = (f'<rect width="{lado}" height="{lado}" rx="{num(lado * 0.22)}" fill="{LARANJA}"/>'
             + caminho_svg(s["c"].mover(dx, dy), BRANCO) + caminho_svg(s["lamina"].mover(dx, dy), BRANCO))
    return svg((0, 0, lado, lado), corpo)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--lisa", action="store_true", help="barra lisa no lugar das setas")
    ap.add_argument("--saida", type=Path, default=SAIDA)
    args = ap.parse_args()
    arquivos = {}
    for tema in TEMAS:
        arquivos[f"celer-{tema}"] = logo(f"celer-{tema}", tema, False)
        arquivos[f"celer-{tema}-barra"] = logo(f"celer-{tema}-barra", tema, True, not args.lisa)
        arquivos[f"celer-compacto-{tema}"] = compacto(f"celer-compacto-{tema}", tema)
    arquivos["celer-icone-escuro"] = icone("celer-icone-escuro", "escuro")
    arquivos["celer-icone-laranja"] = icone("celer-icone-laranja", "laranja")
    arquivos["celer-favicon"] = favicon()
    args.saida.mkdir(parents=True, exist_ok=True)
    for nome, conteudo in arquivos.items():
        (args.saida / f"{nome}.svg").write_text(conteudo, encoding="utf-8")
        print(f"{nome}.svg  {len(conteudo):6d} bytes")
    if args.saida == SAIDA:
        SISTEMA.mkdir(parents=True, exist_ok=True)
        for nome in DO_SISTEMA:
            (SISTEMA / f"{nome}.svg").write_text(arquivos[nome], encoding="utf-8")
        print(f"cópias do sistema em {SISTEMA}")


if __name__ == "__main__":
    main()
