import math, random, pathlib, html
random.seed(7)
BG, INK, MINT, TEAL, LINE, SIG, MUTED = "#08201F", "#EDE8DC", "#8FD8C4", "#2C7A70", "#1C4744", "#FF6A45", "#9DBBB4"
SER, SAN, MONO = "Ser", "San", "Mono"
TOTAL = 12

def T(x, y, s, f=SAN, sz=28, fill=INK, a="start", ls=0, w=400, it=False):
    st = ' font-style="italic"' if it else ''
    return (f'<text x="{x}" y="{y}" font-family="{f}" font-size="{sz}" fill="{fill}" text-anchor="{a}" '
            f'letter-spacing="{ls}" font-weight="{w}"{st}>{html.escape(s)}</text>')
def lines(x, y, arr, lh, **k):
    return "".join(T(x, y+i*lh, s, **k) for i, s in enumerate(arr))
def C(x, y, r, fill="none", stroke="none", sw=1, dash="", op=1):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"{d}/>'
def L(x1, y1, x2, y2, stroke=LINE, sw=1, dash="", op=1):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"{d}/>'
def R(x, y, w, h, fill="none", stroke="none", sw=1, rx=0, op=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{op}"{d}/>'
def pol(cx, cy, r, deg):
    a = math.radians(deg - 90)
    return cx + r*math.cos(a), cy + r*math.sin(a)
def ticks(cx, cy, r, n, ln, stroke=LINE, major=5, sw=1):
    out = []
    for i in range(n):
        l = ln*2 if i % major == 0 else ln
        x1, y1 = pol(cx, cy, r, i*360/n); x2, y2 = pol(cx, cy, r+l, i*360/n)
        out.append(L(x1, y1, x2, y2, stroke, sw))
    return "".join(out)

def frame(n, section, note):
    o = [R(0, 0, 1920, 1080, fill=BG), R(48, 48, 1824, 984, stroke=LINE)]
    for x in (48, 1872):
        for y in (48, 1032):
            o += [L(x-14, y, x+14, y, MINT), L(x, y-14, x, y+14, MINT)]
    o += [T(96, 108, "ATLAS DO CENTRO CIRÚRGICO", MONO, 20, MUTED, ls=3),
          T(1824, 108, f"PRANCHA {n:02d} / {TOTAL}", MONO, 20, MUTED, "end", 3),
          T(96, 1000, note, MONO, 23, MUTED, ls=0),
          T(1824, 1000, section, MONO, 20, MINT, "end", 4)]
    for i in range(61):
        x = 840 + i*4
        o.append(L(x, 101, x, 101 - (12 if i % 10 == 0 else 6), LINE))
    return "".join(o)

def title(arr, y=290, sz=96, sub=None, x=120):
    o = lines(x, y, arr, sz*1.0, f=SER, sz=sz)
    if sub:
        yy = y + (len(arr)-1)*sz + 62 + sz*.42
        o += L(x, yy-42, x+64, yy-42, SIG, 2) + lines(x, yy+8, sub, 42, sz=28, fill=MUTED)
    return o

def lamp(cx, cy, R0, step=21, full=True):
    o = []
    r = 70
    while r <= R0:
        n = int(2*math.pi*r/19)
        t = (r-70)/(R0-70)
        col = INK if t < .18 else (MINT if t < .55 else TEAL)
        rad = 4.6 - 3.2*t
        off = random.random()*360
        for i in range(n):
            x, y = pol(cx, cy, r, off + i*360/n)
            o.append(C(x, y, rad, fill=col))
        r += step
    for k in range(6):
        x, y = pol(cx, cy, R0*0.46, k*60)
        o += [C(x, y, R0*0.11, fill=BG), C(x, y, R0*0.085, fill=INK), C(x, y, R0*0.11, stroke=MINT)]
    o += [C(cx, cy, 56, fill=BG), C(cx, cy, 40, fill=MINT), C(cx, cy, 8, fill=SIG)]
    if full:
        o += [C(cx, cy, R0+28, stroke=LINE), ticks(cx, cy, R0+28, 180, 7)]
    return "".join(o)

P = []
# 1 capa
o = frame(1, "ABERTURA", "[NOMES] · [TURMA] · [PROFESSOR(A)] · [DATA]")
o += lamp(1390, 548, 370)
o += lines(116, 500, ["Centro", "Cirúrgico"], 200, f=SER, sz=220)
o += L(124, 780, 204, 780, SIG, 3) + T(124, 848, "Gestão, rotina e segurança do paciente", SAN, 34, MINT)
P.append(o)

# 2 PODC
o = frame(2, "GESTÃO", "PLANEJAR · ORGANIZAR · DIRIGIR · CONTROLAR")
o += title(["O dia em", "quatro", "movimentos"], 290, 104, ["O controle de hoje reescreve", "o plano de amanhã."])
cx, cy, r = 1260, 548, 270
cols = [MINT, "#5FB3A4", TEAL, "#1F5A54"]
for i, col in enumerate(cols):
    a0, a1 = -42 + i*90, 42 + i*90
    x0, y0 = pol(cx, cy, r, a0); x1, y1 = pol(cx, cy, r, a1)
    o += f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f}" fill="none" stroke="{col}" stroke-width="34"/>'
o += ticks(cx, cy, r-62, 144, 8, LINE, 6)
for i, ch in enumerate("PODC"):
    x, y = pol(cx, cy, 148, i*90)
    o += T(x, y+30, ch, SER, 92, INK, "middle")
o += C(cx, cy, 70, stroke=LINE) + lines(cx, cy-4, ["MAPA", "CIRÚRGICO"], 28, f=MONO, sz=19, fill=MINT, a="middle", ls=2)
x, y = pol(cx, cy, r, -45); o += C(x, y, 13, fill=SIG, stroke=BG, sw=4)
o += T(cx, 208, "PLANEJAR", SAN, 28, INK, "middle", 4, 700) + T(cx, 244, "mapa · escala · materiais", SAN, 24, MUTED, "middle")
o += T(1568, 540, "ORGANIZAR", SAN, 28, INK, ls=4, w=700) + T(1568, 576, "salas · kits · funções", SAN, 24, MUTED)
o += T(cx, 878, "DIRIGIR", SAN, 28, INK, "middle", 4, 700) + T(cx, 914, "liderar · comunicar", SAN, 24, MUTED, "middle")
o += T(952, 540, "CONTROLAR", SAN, 28, INK, "end", 4, 700) + T(952, 576, "atrasos · suspensões", SAN, 24, MUTED, "end")
P.append(o)

# 3 integração
o = frame(3, "INTEGRAÇÃO", "UMA FALHA EM QUALQUER SETOR CHEGA À SALA DE CIRURGIA")
o += title(["Ninguém", "opera", "sozinho"], 290, 112, ["O mapa cirúrgico alinha", "todos os setores."])
cx, cy = 1270, 548
nodes = [(0, "CME", "instrumental estéril"), (60, "FARMÁCIA", "medicamentos e kits"), (120, "BANCO DE SANGUE", "hemocomponentes"),
         (180, "UTI E INTERNAÇÃO", "origem e destino"), (240, "PATOLOGIA E LAB.", "peças e exames"), (300, "LIMPEZA E MANUTENÇÃO", "sala pronta e segura")]
o += C(cx, cy, 300, stroke=LINE, dash="2 9") + C(cx, cy, 200, stroke=LINE) + ticks(cx, cy, 108, 96, 7, TEAL, 8)
for deg, name, desc in nodes:
    x, y = pol(cx, cy, 300, deg)
    xa, ya = pol(cx, cy, 130, deg)
    for k in range(1, 12):
        o += C(xa+(x-xa)*k/12, ya+(y-ya)*k/12, 2.6, fill=MINT)
    o += C(x, y, 20, fill=BG, stroke=MINT, sw=2) + C(x, y, 7, fill=INK)
    if deg == 0:
        o += T(x+40, y-6, name, SAN, 24, INK, ls=3, w=700) + T(x+40, y+28, desc, SAN, 23, MUTED)
    elif deg == 180:
        o += T(x+40, y+6, name, SAN, 24, INK, ls=3, w=700) + T(x+40, y+40, desc, SAN, 23, MUTED)
    elif deg < 180:
        o += T(x+38, y+0, name, SAN, 24, INK, ls=2, w=700) + T(x+38, y+34, desc, SAN, 23, MUTED)
    else:
        o += T(x-38, y+0, name, SAN, 24, INK, "end", 2, 700) + T(x-38, y+34, desc, SAN, 23, MUTED, "end")
o += C(cx, cy, 90, fill=SIG) + lines(cx, cy-4, ["MAPA", "CIRÚRGICO"], 30, f=SAN, sz=23, fill=BG, a="middle", ls=2, w=700)
P.append(o)

# 4 áreas
o = frame(4, "ESPAÇO FÍSICO", "MATERIAL LIMPO ENTRA POR UM FLUXO · MATERIAL SUJO SAI POR OUTRO")
o += title(["Quanto mais", "perto, mais", "rígido"], 290, 104, ["Três camadas protegem", "o paciente aberto."])
o += lines(120, 760, ["NÃO RESTRITA   roupa comum", "SEMIRRESTRITA  privativo e touca", "RESTRITA       + máscara e calçado próprio"], 38, f=MONO, sz=22, fill=MINT)
def dots(x0, y0, x1, y1, sp, rad, col, holes):
    out = []
    y = y0 + sp/2
    while y < y1:
        x = x0 + sp/2
        while x < x1:
            if not any(a <= x <= c and b <= y <= d for a, b, c, d in holes):
                out.append(C(x, y, rad, fill=col))
            x += sp
        y += sp
    return "".join(out)
o += R(820, 160, 980, 790, stroke=TEAL, sw=1.5)
o += dots(820, 160, 1800, 950, 35, 1.8, TEAL, [(1000, 283, 1620, 827), (1080, 178, 1540, 278)])
o += R(1000, 283, 620, 544, fill="#0E302E", stroke=MINT, sw=1.5)
o += dots(1000, 283, 1620, 827, 20, 1.6, TEAL, [(1125, 410, 1495, 700), (1085, 298, 1535, 396)])
o += R(1125, 410, 370, 290, fill=INK)
o += dots(1125, 410, 1495, 700, 10, 1.1, TEAL, [(1150, 440, 1470, 640)])
o += T(1310, 222, "NÃO RESTRITA", SAN, 28, INK, "middle", 5, 700) + T(1310, 260, "vestiários · recepção · espera", SAN, 24, MUTED, "middle")
o += T(1310, 340, "SEMIRRESTRITA", SAN, 28, INK, "middle", 5, 700) + T(1310, 378, "materiais · copa · expurgo", SAN, 24, MUTED, "middle")
o += T(1310, 510, "Restrita", SER, 72, BG, "middle") + lines(1310, 560, ["salas de operação", "lavabos · corredor interno"], 34, sz=24, fill=BG, a="middle")
o += C(1310, 660, 11, fill=SIG)
P.append(o)

# 5 fluxo
o = frame(5, "FLUXO DO PACIENTE", "DOIS IDENTIFICADORES EM CADA ETAPA · O NÚMERO DO LEITO NÃO IDENTIFICA NINGUÉM")
o += lines(120, 270, ["Um paciente,"], 100, f=SER, sz=104) + T(120, 376, "cinco conferências", SER, 104, MINT, it=True)
xs = [250, 605, 960, 1315, 1670]
base = 640
d = f"M96,{base}"
for a, b in zip([96] + xs, xs + [1824]):
    if a == 96 or b == 1824:
        d += f" L{b},{base}"; continue
    m = (a+b)/2
    d += f" L{m-42},{base} l10,-12 l10,12 l12,0 l8,14 l12,-84 l12,106 l8,-36 l14,0 l12,-18 l14,18"
d += f" L1824,{base}"
o += f'<path d="{d}" fill="none" stroke="{TEAL}" stroke-width="2"/>'
st = [("Recepção", ["identidade · jejum", "consentimento", "alergias"]),
      ("Pré-operatório", ["sinais vitais", "acesso venoso", "acolhimento"]),
      ("Transoperatório", ["posicionar", "monitorar", "contar e registrar"]),
      ("Recuperação", ["respiração · dor", "consciência", "Aldrete ≥ 8, em geral"]),
      ("Transferência", ["passagem I-SBAR", "prontuário", "completo"])]
for i, ((name, desc), x) in enumerate(zip(st, xs)):
    col = SIG if i == 2 else MINT
    o += R(x-70, base-100, 140, 200, fill=BG)
    o += C(x, base, 46, fill=BG, stroke=col, sw=2) + C(x, base, 58, stroke=LINE) + ticks(x, base, 58, 48, 4, LINE, 4)
    o += T(x, base+17, str(i+1), SER, 50, col, "middle")
    o += T(x, 510, name, SER, 48, INK, "middle")
    o += lines(x, 768, desc, 38, sz=25, fill=MUTED, a="middle")
P.append(o)

# 6 pausas
o = frame(6, "CIRURGIA SEGURA", "LISTA DE VERIFICAÇÃO DA OMS · LIDA EM VOZ ALTA, COM TODOS PARADOS")
o += title(["Três", "pausas"], 320, 150, ["Ninguém prossegue", "sem a resposta."])
o += L(720, 316, 1824, 316, TEAL, 2)
for i in range(140):
    x = 724 + i*7.9
    o += L(x, 316, x, 324 if i % 5 else 332, LINE)
cols = [(880, "SIGN IN", "antes da anestesia", ["identidade e local", "consentimento", "alergias", "via aérea e sangue"]),
        (1270, "TIME OUT", "antes da incisão", ["equipe se apresenta", "paciente e lado", "antibiótico feito", "riscos previstos"]),
        (1660, "SIGN OUT", "antes de sair da sala", ["contagem correta", "peças identificadas", "falhas anotadas", "cuidados a seguir"])]
for i, (x, code, when, items) in enumerate(cols):
    col = SIG if i == 1 else MINT
    o += C(x, 316, 16, fill=BG, stroke=col, sw=2) + C(x, 316, 6, fill=col)
    o += R(x-34, 390, 22, 150, fill=col) + R(x+12, 390, 22, 150, fill=col)
    o += T(x, 610, code, MONO, 24, col, "middle", 6)
    o += T(x, 672, when, SER, 44, INK, "middle")
    o += L(x-40, 710, x+40, 710, LINE)
    o += lines(x, 760, items, 46, sz=26, fill=MUTED, a="middle")
P.append(o)

# 7 equipe
o = frame(7, "EQUIPE", "LEI 7.498/86 · TÉCNICO E AUXILIAR ATUAM SOB SUPERVISÃO DO ENFERMEIRO")
o += title(["Quem entra", "no campo"], 290, 104, ["Cada posição protege", "a seguinte."])
o += C(150, 700, 14, fill=MINT) + T(182, 708, "dentro do campo estéril", SAN, 26, INK)
o += C(150, 752, 13, stroke=INK, sw=2.5) + T(182, 760, "fora do campo estéril", SAN, 26, INK)
cx, cy = 1300, 560
o += C(cx, cy, 290, fill="#0F332F") + C(cx, cy, 290, stroke=MINT, sw=2, dash="3 10") + ticks(cx, cy, 300, 180, 5)
o += R(cx-68, cy-235, 136, 470, stroke=INK, sw=1.5, rx=30)
o += C(cx, cy-180, 36, stroke=MUTED, sw=1.5) + R(cx-42, cy-132, 84, 190, stroke=MUTED, sw=1.5, rx=36)
o += R(cx-36, cy+66, 30, 140, stroke=MUTED, sw=1.5, rx=14) + R(cx+6, cy+66, 30, 140, stroke=MUTED, sw=1.5, rx=14)
o += C(cx, cy-60, 9, fill=SIG)
o += R(cx+84, cy+196, 130, 54, fill="#0F332F", stroke=MINT, rx=6)
for i in range(9):
    o += L(cx+101+i*12, cy+206, cx+101+i*12, cy+240, MINT, 2)
def person(x, y, sterile):
    ring = C(x, y, 34, stroke=LINE)
    return ring + (C(x, y, 22, fill=MINT) if sterile else C(x, y, 21, fill=BG, stroke=INK, sw=3))
def lab(x, y, name, desc, a="start"):
    return T(x, y, name, SAN, 26, INK, a, 1, 700) + T(x, y+32, desc, SAN, 23, MUTED, a)
o += L(1150, 540, 970, 540, MUTED) + person(1150, 540, True) + lab(954, 534, "Cirurgião", "conduz o ato", "end")
o += L(1450, 520, 1610, 520, MUTED) + person(1450, 520, True) + lab(1624, 514, "Cir. auxiliar", "apoia o cirurgião", "start")
o += L(1450, 690, 1610, 690, MUTED) + person(1450, 690, True) + lab(1624, 684, "Instrumentador", "mesa e material")
o += person(cx, 205, False) + lab(1350, 196, "Anestesiologista", "anestesia e sinais vitais")
o += person(960, 830, False) + lab(912, 824, "Circulante", "dá suporte à sala", "end")
o += person(960, 320, False) + lab(912, 314, "Enfermeiro", "gerencia", "end")
P.append(o)

# 8 materiais
o = frame(8, "MATERIAIS E INSUMOS", "VALIDADE · EMBALAGEM ÍNTEGRA · LOTE REGISTRADO · PRIMEIRO QUE VENCE, PRIMEIRO QUE SAI")
o += title(["Nada entra", "sem nome,", "nada sai", "sem conta"], 280, 96)
o += L(120, 650, 184, 650, SIG, 2)
o += L(120, 710, 180, 710, MINT, 4) + T(204, 718, "fluxo limpo", SAN, 26, INK)
o += L(120, 762, 180, 762, SIG, 4, "10 8") + T(204, 770, "fluxo sujo", SAN, 26, INK)
def arrow(x1, y1, x2, y2, col, dash=""):
    a = math.atan2(y2-y1, x2-x1)
    h = "".join(L(x2, y2, x2-18*math.cos(a+s), y2-18*math.sin(a+s), col, 3) for s in (.45, -.45))
    return L(x1, y1, x2, y2, col, 3, dash) + h
o += arrow(1100, 290, 1490, 290, MINT) + arrow(1640, 420, 1640, 660, MINT)
o += arrow(1490, 790, 1100, 790, SIG, "12 9") + arrow(960, 660, 960, 420, SIG, "12 9")
for x, y, n, d in [(960, 290, "CME", "esteriliza"), (1640, 290, "Arsenal", "guarda"), (1640, 790, "Sala", "usa e conta"), (960, 790, "Expurgo", "recebe o sujo")]:
    o += C(x, y, 116, fill=BG, stroke=MINT, sw=1.5) + ticks(x, y, 120, 72, 5, LINE, 6)
    o += T(x, y+6, n, SER, 50, INK, "middle") + T(x, y+46, d, SAN, 23, MUTED, "middle")
def tally(x, y):
    s = "".join(L(x+i*14, y, x+i*14, y+62, INK, 3) for i in range(4))
    return s + L(x-10, y+50, x+52, y+12, SIG, 3)
for i in range(3):
    x = 1180 + i*108
    o += tally(x, 480)
    o += T(x+21, 590, ["antes", "durante", "depois"][i], MONO, 20, MINT, "middle")
o += T(1301, 646, "compressas · agulhas · instrumentos", SAN, 23, MUTED, "middle")
P.append(o)

# 9 metas
o = frame(9, "SEGURANÇA DO PACIENTE", "METAS INTERNACIONAIS · JOINT COMMISSION INTERNATIONAL")
o += title(["Seis metas,", "um só", "paciente"], 290, 104, ["Falhar em uma compromete", "todas as outras."])
m = ["identificar", "comunicar", "medicar com vigilância", "operar com segurança", "prevenir infecção", "prevenir quedas"]
for i, name in enumerate(m):
    x, y = 920 + (i % 3)*360, 355 + (i // 3)*385
    col = SIG if i == 3 else MINT
    o += C(x, y, 112, stroke=col, sw=2) + ticks(x, y, 120, 90, 6, LINE, 5)
    for k in range((i+1)):
        px, py = pol(x, y, 90, k*360/6)
        o += C(px, py, 6, fill=col)
    o += T(x, y+34, str(i+1), SER, 100, INK, "middle")
    o += T(x, y+180, name, SAN, 26, INK, "middle")
P.append(o)

# 10 infecção
o = frame(10, "BIOSSEGURANÇA", "PROTEÇÃO DA EQUIPE (NR 32): EPI, SEM REENCAPAR AGULHAS, DESCARTE EM RECIPIENTE RÍGIDO")
o += T(120, 250, "Contra o que não se vê", SER, 104, INK)
for i, (name, n, items) in enumerate([
        ("Antes", 420, ["banho e preparo da pele", "tricotomizador, sem lâmina", "antibiótico no horário"]),
        ("Durante", 130, ["antissepsia das mãos", "técnica asséptica", "porta fechada"]),
        ("Depois", 36, ["curativo asséptico", "higiene das mãos", "limpeza da sala"])]):
    x, y = 390 + i*570, 510
    o += C(x, y, 172, stroke=MINT, sw=1.5) + C(x, y, 184, stroke=LINE) + ticks(x, y, 190, 120, 5, LINE, 10)
    for k in range(n):
        rr = 160*math.sqrt((k+.5)/n); a = k*137.508
        px, py = pol(x, y, rr, a)
        o += C(px, py, 2.6 + random.random()*1.8, fill=SIG if i == 0 else (SIG if k % 4 == 0 else TEAL))
    o += T(x, 766, name, SER, 56, INK, "middle")
    o += lines(x, 824, items, 40, sz=26, fill=MUTED, a="middle")
P.append(o)

# 11 I-SBAR
o = frame(11, "COMUNICAÇÃO", "EXEMPLO FICTÍCIO: “SR. JOÃO, 62 ANOS, PÓS-PRÓTESE DE QUADRIL, PA 100 × 60. VIGIAR A CADA 15 MIN.”")
o += lines(120, 270, ["Passar o caso"], 100, f=SER, sz=104) + T(120, 372, "sem perder nada", SER, 104, MINT, it=True)
o += L(250, 790, 1670, 790, TEAL, 2)
for i, (ch, name, q) in enumerate([("I", "Identificação", "quem é quem?"), ("S", "Situação", "o que há agora?"), ("B", "Breve histórico", "o que veio antes?"),
                                  ("A", "Avaliação", "o que observei?"), ("R", "Recomendação", "o que fazer?")]):
    x = 250 + i*355
    col = SIG if ch == "R" else INK
    o += T(x, 700, ch, SER, 300, col, "middle")
    o += C(x, 790, 13, fill=BG, stroke=SIG if ch == "R" else MINT, sw=2)
    o += T(x, 858, name, SAN, 30, INK, "middle", 1, 700) + T(x, 900, q, SAN, 25, MUTED, "middle")
P.append(o)

# 12 fim
o = frame(12, "CONCLUSÃO", "FONTES: LEI 7.498/86 · RDC 15/2012 E 50/2002 · PROTOCOLO CIRURGIA SEGURA (MS, 2013) · SOBECC · JCI")
o += lamp(1420, 540, 330)
o += lines(116, 340, ["Segurança é"], 120, f=SER, sz=128) + T(116, 476, "rotina.", SER, 128, MINT, it=True)
o += lines(120, 580, ["Organização, equipe que fala e um", "técnico de enfermagem atento", "em cada etapa."], 46, sz=32, fill=MUTED)
o += L(120, 752, 200, 752, SIG, 3) + T(116, 862, "Obrigado. Perguntas?", SER, 80, INK)
P.append(o)

css = "@page{size:1920px 1080px;margin:0}html,body{margin:0;padding:0;background:%s}" % BG
css += "".join(f"@font-face{{font-family:{fam};src:url(fonts/{f});font-weight:{w};font-style:{s}}}" for fam, f, w, s in [
    (SER, "InstrumentSerif-Regular.ttf", 400, "normal"), (SER, "InstrumentSerif-Italic.ttf", 400, "italic"),
    (SAN, "InstrumentSans-Regular.ttf", 400, "normal"), (SAN, "InstrumentSans-Bold.ttf", 700, "normal"),
    (MONO, "GeistMono-Regular.ttf", 400, "normal")])
css += "svg{display:block;break-after:page;text-rendering:geometricPrecision}svg:last-child{break-after:auto}text{white-space:pre}"
assert len(P) == TOTAL
doc = f'<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><title>Atlas do Centro Cirúrgico</title><style>{css}</style><body>' + "".join(
    f'<svg width="1920" height="1080" viewBox="0 0 1920 1080" xml:space="preserve">{p}</svg>' for p in P) + "</body></html>"
pathlib.Path("atlas.html").write_text(doc)
