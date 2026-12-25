import json,html
from art import *
A={}
def art(k,alt,svg,labs=()): A[k]=(alt,svg,labs)
art('conceito','Sala de cirurgia: foco de luz sobre paciente na mesa, com a abertura do campo em destaque',
 p('M300 130L560 130L640 340H220Z',Y,ex='opacity=".35"')+lamp(430,120,1,W,B)+r(110,390,600,30,B,12)+r(380,420,60,90,B)+r(280,506,260,26,B,13)
 +c(185,340,50,SK[0])+p('M134 332C134 264 236 264 236 332Q185 310 134 332Z',B)+p('M240 390V350Q250 300 330 298H620Q690 300 692 390Z',B)+p('M380 298Q440 268 500 298Q440 326 380 298Z',Y))
art('rotina','Quadro do mapa cirúrgico com uma linha em destaque e um relógio marcando oito horas',
 r(20,30,600,440,W,24)+r(20,30,600,84,M,24)+r(20,90,600,24,M)+''.join(r(50,y,540,64,Y if i==0 else P,12) for i,y in enumerate((140,222,304,386)))
 +''.join(r(74,y+22,w,20,D,10)+r(230,y+22,w2,20,D,10)+r(440,y+22,w3,20,D,10) for y,w,w2,w3 in((140,90,150,110),(222,90,120,90),(304,90,160,120),(386,90,130,80)))
 +c(655,410,125,W,D,14)+p('M655 410V330','none',D,14)+p('M655 410L599 442','none',D,14)+c(655,410,12,D))
def podc():
    s=arrow(372,130,430,130,B)+arrow(550,250,550,306,B)+arrow(428,430,370,430,B)+arrow(250,310,250,254,B)
    for x,y,f in((250,130,Y),(550,130,W),(550,430,W),(250,430,W)): s+=c(x,y,112,f,B,8)
    return s
art('podc','Ciclo de quatro etapas: planejar, organizar, dirigir e controlar',podc(),[(x-110,y-62,220,f'<span style="font-size:84px;line-height:1;font-weight:800;font-family:\'Bricolage Grotesque\',Arial,sans-serif">{l}</span><br>{w}',28,D) for x,y,l,w in((250,130,'P','Planejar'),(550,130,'O','Organizar'),(550,430,'D','Dirigir'),(250,430,'C','Controlar'))])
S=[(120,90,'CME'),(680,90,'Farmácia'),(110,280,'Internação'),(690,280,'Laboratório'),(120,470,'UTI'),(680,470,'Higienização')]
art('integracao','Centro Cirúrgico ligado a CME, farmácia, internação, laboratório, UTI e higienização',
 ''.join(p(f'M400 280L{x} {y}','none',M,8) for x,y,_ in S)+c(400,280,122,Y)+''.join(r(x-110,y-44,220,88,W,44) for x,y,_ in S),
 [(290,244,220,'<b>Centro<br>Cirúrgico</b>',32,D)]+[(x-110,y-20,220,f'<b>{t}</b>',30,D) for x,y,t in S])
art('areas','Três áreas, uma dentro da outra: não restrita, semirrestrita e, no centro, restrita',
 r(10,10,780,540,W,44,B,8)+r(90,110,620,390,M,38)+r(180,220,440,230,B,30,Y,14),
 [(200,38,400,'<b>Não restrita</b>',36,D),(200,140,400,'<b>Semirrestrita</b>',36,D),(180,306,440,'<b>Restrita</b>',52,W)])
art('ambientes','Foco cirúrgico, monitor em suporte e carrinho de anestesia',
 lamp(140,160,.82,W,P)+p('M400 280V500M330 510H470','none',P,16)+monitor(280,80,240,190,W)
 +r(580,170,180,330,W,18)+r(604,196,132,80,D,10)+p('M618 240h30l12 -24l16 40l12 -16h34','none',Y,6)+''.join(r(604,y,132,46,M,8)+r(650,y+18,40,10,D,5) for y in(300,360,420))+c(612,518,18,P)+c(728,518,18,P)
 +p('M580 330Q520 350 530 410','none',P,12)+p('M530 400Q486 440 530 490Q574 440 530 400Z',M)
 +r(50,390,240,24,W,8)+r(150,414,40,96,W)+r(100,500,140,20,W,10)+p('M70 390Q74 350 120 350H262Q286 352 286 390Z',M))
art('srpa','Paciente em leito de recuperação, coberta e ligada ao monitor',
 monitor(420,20,300,190,B)+p('M130 330V60M90 60H170','none',B,12)+r(142,74,60,96,Y,14)+p('M172 170V250Q180 300 270 300','none',B,6)+bed(150,330,B,B,1)+p('M440 210Q430 260 400 296','none',B,6))
art('circulacao','Setas separadas para pessoas, material limpo e material usado, este no sentido contrário',
 ''.join(p(d,f) for d,f in(('M30 40H650V10L780 90L650 170V140H30Z',W),('M30 230H650V200L780 280L650 360V330H30Z',M),('M770 420H150V390L20 470L150 550V520H770Z',Y))),
 [(70,66,560,'<b>Pessoas</b>',42,D),(70,256,560,'<b>Material limpo</b>',42,D),(170,446,560,'<b>Material usado</b>',42,D)])
art('enfermagem','Três profissionais de enfermagem lado a lado',
 person(150,540,1.15,1,M,W)+person(650,540,1.15,2,M,W)+person(400,540,1.4,0,Y,B))
art('dupla','Circulante com pacote de material e instrumentador diante da mesa de instrumental',
 person(200,540,1.35,2,M,W)+r(130,400,140,100,M,12)+p('M130 450H270M200 400V500','none',D,6)+p('M400 60V540','none',M,8,'stroke-dasharray="4 26"')
 +person(600,540,1.35,1,Y,M)+r(450,440,310,100,W,12)+p('M490 520V470M540 520V470M590 520V470M640 520V470','none',D,12)+c(712,494,26,Y))
art('medicos','Cirurgiã com bisturi e anestesiologista ao lado do monitor',
 person(190,540,1.35,0,B,W)
 +person(520,540,1.35,1,M,B)+p('M720 250V530M680 534H760','none',B,12)+monitor(640,110,150,140,B)
 +g('translate(190 455) rotate(24)',r(-10,-50,20,120,B,8),p('M-10 -50L10 -50L10 -124Q-10 -104 -10 -50Z',Y,D,4)))
art('lideranca','Líder à frente com prancheta e a equipe atrás',
 person(170,470,1.05,2,M,M)+person(630,470,1.05,1,M,M)+person(400,550,1.5,0,Y,W)+r(330,380,140,170,D,12)+r(346,404,108,130,W,6)+r(376,370,48,24,Y,8)+''.join(r(360,y,80,10,M,5) for y in(430,456,482,508)))
art('preparo','Mesa de instrumental montada com bisturi, tesoura, pinça, cuba e gazes',
 r(20,60,760,440,W,28,B,8)+r(56,96,688,368,B,18)
 +g('translate(150 280)',r(-12,-30,24,160,W,10),p('M-12 -30H12V-130Q-12 -100 -12 -30Z',P))
 +scissors('translate(280 350) scale(1.15)',W)+g('translate(410 270)',p('M-22 -140Q-26 0 0 140Q26 0 22 -140','none',W,14))
 +c(570,210,78,P)+c(570,210,54,M)+r(490,330,84,84,Y,10)+r(590,330,84,84,Y,10)+p('M490 372H574M532 330V414M590 372H674M632 330V414','none',W,5))
art('conferencia','Lista de conferência marcada, com seringa e ampola',
 r(60,40,370,500,W,26)+r(170,14,150,56,M,16)+''.join(r(100,y,56,56,Y,12)+check(128,y+30,.72,D,9)+r(180,y+18,w,20,M,10) for y,w in((120,200),(220,160),(320,190),(420,140)))
 +g('translate(540 300) rotate(14)',r(-34,-120,68,220,W,10),r(-34,-20,68,120,Y,8),p('M0 -120V-200','none',W,8),p('M0 100V170M-36 172H36','none',W,14))
 +g('translate(700 380)',p('M-46 130V-40Q-46 -70 -16 -84V-140H16V-84Q46 -70 46 -40V130Z',M),r(-46,10,92,64,W)))
def shelf():
    s=''
    for j,y in enumerate((40,300)):
        s+=r(20,y+200,760,22,B,8)
        for i,x in enumerate((50,240,430,620)):
            f=Y if (i==0 and j==0) else W
            s+=r(x,y+50,150,150,f,10,B,7)+p(''.join(f'M{x+30+k*13} {y+110}v54' for k in range(8)),'none',D,5 )+r(x+30,y+76,90,14,M,7)
    return s
art('estoque','Prateleira com caixas etiquetadas; a que vence primeiro está em destaque',shelf())
def gauze(x,ok):
    s=r(x,120,220,260,Y if ok else M,16)+r(x+36,170,148,148,W,8)+p(f'M{x+73} 170v148M{x+110} 170v148M{x+147} 170v148M{x+36} 207h148M{x+36} 244h148M{x+36} 281h148','none',P,4)
    if not ok: s+=p(f'M{x+20} 140L{x+200} 360M{x+200} 140L{x+20} 360','none',D,16)
    return s
art('desperdicio','Três pacotes de gaze: dois riscados como perdidos e um usado',gauze(40,0)+gauze(290,0)+gauze(540,1),
 [(20,420,760,'2 de cada 3 pacotes de gaze <br>perdidos em um hospital',32,W)])
art('recepcao','Pulseira de identificação no punho do paciente',
 r(-20,210,480,150,SK[0],60)+r(430,200,170,170,SK[0],50)+''.join(r(560,y,190 if i in(1,2) else 160,36,SK[0],18) for i,y in enumerate((204,246,288,330)))+p('M462 240L560 158','none',SK[0],48)
 +r(200,190,190,190,Y,20,B,8)+r(226,220,138,18,D,9)+r(226,250,100,14,D,7)+p(''.join(f'M{232+k*14} 290v56' for k in range(10)),'none',D,6))
art('assistencia','Maca levando a paciente até a sala de operação',
 r(560,30,220,490,W,18)+r(584,54,172,466,D)+lamp(670,190,.55,W,M)+g('translate(20 220) scale(1.02)',bed(0,60,P,M,2))+p('M30 520H780','none',M,8)+arrow(120,130,430,130,Y,18))
def tri():
    s=p('M130 240H670','none',B,12)
    for x,f in((130,W),(400,Y),(670,W)): s+=c(x,240,112,f,B,10)+check(x,248,1.7,B,24)
    return s
art('checklist','As três pausas do checklist: entrada, pausa e saída',tri(),[(x-130,384,260,f'<b>{t}</b>',40,D) for x,t in((130,'Entrada'),(400,'Pausa'),(670,'Saída'))])
art('transferencia','Profissional empurra a maca na transferência da paciente',
 person(150,470,1.15,1,Y,W)+g('translate(250 260) scale(.98)',bed(0,60,P,M,2))+arrow(420,130,730,130,Y,18)+p('M30 500H780','none',M,8))
art('erros','Radiografia do tórax com uma tesoura esquecida dentro do corpo',
 r(130,10,540,540,D,30,B,10)+p('M400 60V500','none',M,22,'stroke-dasharray="14 26"')
 +''.join(p(f'M384 {y}Q{250-k*8} {y-34} {226-k*10} {y+80}M416 {y}Q{550+k*8} {y-34} {574+k*10} {y+80}','none',M,14) for k,y in enumerate((120,190,260,330)))
 +p('M260 80Q330 60 384 84M540 80Q470 60 416 84','none',M,14)+scissors('translate(480 400) rotate(24) scale(1.15)',Y))
def virus(x,y,q):
    import math
    return ''.join(p(f'M{x+q*math.cos(a*.785):.0f} {y+q*math.sin(a*.785):.0f}L{x+1.45*q*math.cos(a*.785):.0f} {y+1.45*q*math.sin(a*.785):.0f}','none',M,8) for a in range(8))+c(x,y,q,M)+c(x-q*.3,y-q*.2,q*.18,B)+c(x+q*.3,y+q*.25,q*.22,B)
SH='M400 40Q500 110 600 104V270Q596 440 400 530Q204 440 200 270V104Q300 110 400 40Z'
art('biosseguranca','Escudo com gota de água protegendo contra microrganismos',
 p(SH,W)+p('M400 150Q500 290 500 350A100 100 0 0 1 300 350Q300 290 400 150Z',Y)+virus(90,130,44)+virus(710,110,36)+virus(80,400,34)+virus(715,390,48))
def cheese():
    s=''
    for i,x in enumerate((180,340,500)):
        s+=r(x,40,96,480,W,22,B,8)+''.join(c(x+48,y,24,P,B,6) for y in((130,290,430),(210,290,440),(120,390))[i])
    return s+p('M20 290H480','none',Y,18)+p('M470 262L496 290L470 318','none',Y,18)
art('protocolos','Barreiras em sequência; o erro passa pelas duas primeiras e para na terceira',cheese()+c(690,280,86,B)+check(690,288,1.4,W,20))
art('comunicacao','Duas profissionais conversam: uma fala, a outra repete para confirmar',
 person(180,550,1.15,2,M,W)+person(620,550,1.15,0,Y,W)
 +p('M60 20H340Q364 20 364 44V110Q364 134 340 134H230L196 166V134H60Q36 134 36 110V44Q36 20 60 20Z',P)+p('M460 20H740Q764 20 764 44V110Q764 134 740 134H604V166L570 134H460Q436 134 436 110V44Q436 20 460 20Z',Y)
 +r(76,54,240,16,B,8)+r(76,86,160,16,B,8)+r(476,54,240,16,D,8)+r(476,86,160,16,D,8))
# person topo = y-330*s ; ok

SEC={1:'1. Funcionamento do Centro Cirúrgico',2:'2. Espaço físico e divisão das áreas',3:'3. Equipe e atribuições dos profissionais',4:'4. Controle de insumos e materiais',5:'5. Fluxo do paciente no Centro Cirúrgico',6:'6. Segurança do paciente e prevenção de erros'}
from notas import N
SL=[(1,'func-1','conceito','rotina'),(1,'func-2','podc','integracao'),(2,'espaco-1','areas','ambientes'),(2,'espaco-2','srpa','circulacao'),(3,'equipe-1','enfermagem','dupla'),(3,'equipe-2','medicos','lideranca'),(4,'insumos-1','preparo','conferencia'),(4,'insumos-2','estoque','desperdicio'),(5,'fluxo-1','recepcao','assistencia'),(5,'fluxo-2','checklist','transferencia'),(6,'seguranca-1','erros','biosseguranca'),(6,'seguranca-2','protocolos','comunicacao')]
def half(k,dark,sec=''):
    alt,svg,labs=A[k]; t,_=N[k]
    l=''.join(f'<p class="lab" style="left:{x}px;top:{y}px;width:{w}px;font-size:{s}px;color:{col}">{h}</p>\n' for x,y,w,h,s,col in labs)
    return f'''<div class="metade {'escura' if dark else 'clara'}" style="left:{960 if dark else 0}px">
{f'<p class="secao">{sec}</p>' if sec else ''}
<div class="desenho">
<svg aria-label="{alt}" width="800" height="560" viewBox="0 0 800 560" style="position:absolute;left:0;top:0;width:800px;height:560px">{svg}</svg>
{l}</div>
<h2 class="top">{t.replace('Pós-Anestésica','<span style="white-space:nowrap">Pós-Anestésica</span>')}</h2>
</div>
'''
out='project/slides/'
def w(i,s): open(out+i+'.html','w').write(s)
for n,i,a,b in SL:
    w(i,f'<section id="{i}" lang="pt-BR" data-transition="fade">\n{half(a,0,SEC[n])}{half(b,1)}<aside>**{N[a][0]}**\n{N[a][1]}\n\n**{N[b][0]}**\n{N[b][1]}</aside>\n</section>\n')
FOLD='<svg data-alt="decorative" width="1920" height="1080" viewBox="0 0 1920 1080" style="position:absolute;left:0;top:0;width:1920px;height:1080px"><path d="M640 0V1080M1280 0V1080M0 360H1920M0 720H1920" stroke="#3a6ab8" stroke-width="3" fill="none"/><path d="M648 0V1080M1288 0V1080M0 368H1920M0 728H1920" stroke="#17427f" stroke-width="5" fill="none"/></svg>'
w('capa',f'''<section id="capa" class="pano" lang="pt-BR" data-transition="fade">
{FOLD.replace('V1080','V880')}
<div class="janela" style="left:210px;top:190px;width:1500px;height:660px;border-radius:330px;padding:150px 190px 0">
<h1 style="font-size:156px;line-height:1;font-weight:800">Centro Cirúrgico</h1>
<p style="font-size:46px;line-height:1.35;margin-top:32px">Gestão, equipe e segurança do paciente</p>
</div>
<p style="position:absolute;left:112px;top:930px;width:1696px;font-size:32px;text-align:center;color:#eaf1fd">[Nomes do grupo], [turma], [professor(a)], [data]</p>
<aside>{N['capa']}</aside>
</section>
''')
ic=[r(20,14,110,130,W,12,B,7)+r(50,4,50,22,Y,8)+check(75,84,1,B,10),g('translate(75 150) scale(.44)',person(0,0,1,1,Y,B)),g('translate(46 150) scale(.33)',person(0,0,1,2,M,B))+g('translate(112 150) scale(.33)',person(0,0,1,0,Y,D)),g('translate(-32 4) scale(.27)',p(SH,B),check(400,290,3.2,Y,40))]
tt=N['fim'][0]
w('conclusao',f'''<section id="conclusao" class="pano" lang="pt-BR" data-transition="fade">
{FOLD}
<div class="janela" style="left:112px;top:84px;width:1696px;height:912px;border-radius:130px;padding:76px 110px">
<h2 style="font-size:60px;line-height:1.1;font-weight:800;width:1400px">7. Conclusão: importância da administração no Centro Cirúrgico</h2>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:64px 56px;margin-top:72px">
'''+''.join(f'<div style="display:flex;gap:32px;align-items:center"><svg data-alt="decorative" width="150" height="160" viewBox="0 0 150 160" style="width:150px;height:160px">{ic[i]}</svg><h3 style="font-size:42px;line-height:1.2;width:500px">{tt[i]}</h3></div>\n' for i in range(4))+f'''</div>
<p style="font-size:42px;margin-top:64px"><b>Obrigado pela atenção!</b></p>
</div>
<aside>{N['fim'][1]}</aside>
</section>
''')
w('fontes',f'''<section id="fontes" lang="pt-BR" data-transition="fade">
<div style="position:absolute;left:112px;top:84px;width:1696px">
<h2 style="font-size:60px;line-height:1.1;font-weight:800">Fontes</h2>
<ul style="font-size:32px;line-height:1.5;margin-top:32px">
{''.join(f'<li>{x}</li>' for x in N['fontes'])}
</ul>
</div>
<aside>{N['fontes_n']}</aside>
</section>
''')
o=['capa']+[x[1] for x in SL]+['conclusao','fontes']
d={"v":5,"createdOnFiles":{"v":1,"at":"2026-12-25T03:54:08Z"},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},"title":"Centro Cirúrgico: gestão, equipe e segurança","order":o,"cover":"capa","sections":{"s0":{"description":"Abertura","start":"capa"},**{f"s{n}":{"description":SEC[n],"start":next(x[1] for x in SL if x[0]==n)} for n in SEC},"s7":{"description":"7. Conclusão e fontes","start":"conclusao"}},"faces":{"bricolage-grotesque":{"family":"Bricolage Grotesque","href":"https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@400..800&display=swap"},"public-sans":{"family":"Public Sans","href":"https://fonts.googleapis.com/css2?family=Public+Sans:wght@400..800&display=swap"}},"designSystems":[]}
json.dump(d,open('project/deck.json','w'),ensure_ascii=False)
open('project/deck.css','w').write('''body{font-family:'Public Sans',Arial,sans-serif;color:#14233f;}
section{background:#f1f5fc;}
h1,h2,h3{font-family:'Bricolage Grotesque',Arial,sans-serif;margin:0;color:#14233f;}
p{margin:0;}
.pano{background:#1d4e9e;}
.janela{position:absolute;box-sizing:border-box;background:#f8fafe;border:14px solid #ffc93c;}
.metade{position:absolute;top:0;width:960px;height:1080px;box-sizing:border-box;}
.clara{background:#dce7f8;}
.escura{background:#1d4e9e;}
.secao{position:absolute;left:80px;top:64px;width:840px;font-size:34px;line-height:1.25;font-weight:600;color:#1d4e9e;}
.desenho{position:absolute;left:80px;top:190px;width:800px;height:560px;}
.top{position:absolute;left:80px;top:810px;width:800px;font-size:54px;line-height:1.12;font-weight:700;}
.escura .top{color:#f8fafe;}
.lab{position:absolute;margin:0;line-height:1.2;text-align:center;}
''')
