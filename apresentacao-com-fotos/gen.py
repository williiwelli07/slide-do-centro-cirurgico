import json,os
from notas_base import N
def R(k,a,b):
    t,x=N[k]; assert x.count(a)==1,(k,a); N[k]=(t,x.replace(a,b))
R('ambientes',' No desenho aparecem o foco, o monitor e o carrinho de anestesia.',' Aponte na foto os que aparecem.')
R('estoque',': a caixa amarela do desenho','')
R('protocolos',', como no desenho','')
R('erros','O desenho mostra o erro cirúrgico mais notificado entre os que comparamos: objeto esquecido dentro do corpo. Foram 370 casos','O erro cirúrgico mais notificado entre os que comparamos é o objeto esquecido dentro do corpo: 370 casos')
SEC={1:'Funcionamento do Centro Cirúrgico',2:'Espaço físico e divisão das áreas',3:'Equipe e atribuições',4:'Controle de insumos e materiais',5:'Fluxo do paciente',6:'Segurança do paciente'}
# id, seção, layout (d=foto à direita, e=à esquerda, c=foto cheia), palavras-chave
S=[('conceito',1,'c',['Área crítica','Acesso restrito','Cirurgia com segurança']),
('rotina',1,'d',['Agenda do dia','Sala, equipe e horário','Limpeza entre cirurgias']),
('podc',1,'e',['Planejar','Organizar','Dirigir','Controlar']),
('integracao',1,'d',['CME','Farmácia e laboratório','Internação e UTI','Higienização']),
('areas',2,'e',['Não restrita','Semirrestrita','Restrita']),
('ambientes',2,'c',['Mesa e foco cirúrgico','Aparelho de anestesia','Monitor']),
('srpa',2,'d',['Monitorização','Dor e temperatura','Consciência']),
('circulacao',2,'e',['Roupa privativa','Porta fechada','Limpo e usado não se cruzam']),
('enfermagem',3,'c',['Enfermeiro coordena','Técnico assiste e circula','Auxiliar apoia']),
('dupla',3,'d',['Circulante: fora do campo','Instrumentador: dentro do campo','Contagem juntos']),
('medicos',3,'e',['Cirurgião opera','Anestesiologista vigia','Alta da SRPA é médica']),
('lideranca',3,'d',['Escala','Funções claras','Apoio à equipe']),
('preparo',4,'e',['Sala limpa','Equipamento testado','Material certo']),
('conferencia',4,'d',['Embalagem íntegra','Nome, dose e validade','Teste antes do uso']),
('estoque',4,'e',['Estoque mínimo','Vence primeiro, sai primeiro','Etiqueta no prontuário']),
('desperdicio',4,'d',['Abrir só quando pedir','Kit por cirurgia','Registrar o gasto']),
('recepcao',5,'e',['Nome e nascimento','Pulseira','Jejum e alergias']),
('assistencia',5,'c',['Acolher','Posicionar','Aquecer e monitorar']),
('checklist',5,'d',['Entrada','Pausa','Saída']),
('transferencia',5,'e',['Aldrete e Kroulik','Alta médica','Passagem do caso']),
('erros',6,'d',['Objeto esquecido','Lado ou paciente errado','Queda e queimadura']),
('biosseguranca',6,'e',['Mãos limpas','EPI completo','Agulha na caixa rígida']),
('protocolos',6,'d',['Seis metas internacionais','Local marcado','Contagem conferida']),
('comunicacao',6,'c',['Repetir a ordem','SBAR','Notificar o erro'])]
F=json.load(open('fotos.json')) if os.path.exists('fotos.json') else {}
U=json.load(open('urls.json')) if os.path.exists('urls.json') else {}
def img(k,w,h,x=0,y=0,extra=''):
    f=F.get(k,{}); src=U.get(k) or (f"../../fotos/{k}.jpg" if f else '')
    return f'<img {f"src={chr(34)}{src}{chr(34)} " if src else ""}alt="{f.get("alt","Foto a incluir")}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:cover;object-position:{f.get("pos","50% 50%")}{extra}">'
def inteira(k,x):
    f=F[k]; h=round(1060*f['h']/f['w']); return f'<div style="position:absolute;left:{x}px;top:0;width:1060px;height:1080px;background:#0f2f35"></div>\n'+img(k,1060,h,x,(1080-h)//2)
def slide(k,n,l,kw):
    t,x=N[k]; t=t.replace('Recuperação pós-anestésica e transferência do paciente','Recuperação<br>pós-anestésica e transferência do paciente').replace('Pós-Anestésica','<span style="white-space:nowrap">Pós-Anestésica</span>')
    ul=''.join(f'<li>{i}</li>' for i in kw); num=f'<p class="tema">{n}. {SEC[n]}</p>'
    nota=f'<aside>{x}'+('\n\nA foto ilustra o tema e não mostra o hospital citado.' if False else '')+'</aside>'
    if l=='c': b=f'{img(k,1920,720)}\n<div class="faixa">\n<div style="width:860px">{num}<h2>{t}</h2></div>\n<ul class="chaves" style="width:720px">{ul}</ul>\n</div>'
    else:
        px,tx=(860,0) if l=='d' else (0,1060)
        b=f'{inteira(k,px) if F.get(k,{}).get("nd") else img(k,1060,1080,px)}\n<div class="lado" style="left:{tx}px">\n{num}<h2>{t}</h2>\n<ul class="chaves" style="margin-top:56px">{ul}</ul>\n</div>'
    return f'<section id="{k}" lang="pt-BR" data-transition="fade">\n{b}\n{nota}\n</section>\n'
out='project/slides/'
def w(i,s): open(out+i+'.html','w').write(s)
for s in S: w(s[0],slide(*s))
w('capa',f'''<section id="capa" lang="pt-BR" data-transition="fade">
{img('capa',1060,1080,860)}
<div style="position:absolute;left:0;top:0;width:980px;height:1080px;background:#0f2f35;box-sizing:border-box;padding:128px 96px;display:flex;flex-direction:column;justify-content:space-between">
<div style="margin-top:150px"><h1 style="font-size:140px;line-height:1.02;font-weight:700;color:#f5f9f8">Centro Cirúrgico</h1>
<p style="font-size:46px;line-height:1.3;color:#8fd3c8;margin-top:36px">Gestão, rotina e segurança do paciente</p></div>
<p style="font-size:30px;line-height:1.4;color:#e8f3f1">[Nomes do grupo]<br>[Turma], [professor(a)], [data]</p>
</div>
<aside>{N['capa']}</aside>
</section>
''')
tt=N['fim'][0]
w('conclusao',f'''<section id="conclusao" lang="pt-BR" data-transition="fade">
{img('conclusao',1060,1080,860)}
<div class="lado" style="left:0;background:#0f2f35">
<p class="tema" style="color:#8fd3c8">7. Conclusão</p><h2 style="color:#f5f9f8;font-size:56px">Importância da administração no Centro Cirúrgico</h2>
<ul class="chaves" style="margin-top:48px;color:#e8f3f1;font-size:38px">{''.join(f'<li>{i}</li>' for i in tt)}</ul>
<p style="font-size:38px;font-weight:700;color:#8fd3c8;margin-top:56px">Agradecemos a atenção!</p>
</div>
<aside>{N['fim'][1]}</aside>
</section>
''')
w('fontes',f'''<section id="fontes" lang="pt-BR" data-transition="fade">
<div style="position:absolute;left:112px;top:84px;width:1696px"><h2>Fontes</h2>
<ul style="font-size:30px;line-height:1.5;margin-top:32px">{''.join(f'<li>{i}</li>' for i in N['fontes'])}</ul></div>
<aside>{N['fontes_n']}</aside>
</section>
''')
o=['capa']+[s[0] for s in S]+['conclusao','fontes']
if F:
    gr={}
    for k in o:
        if k in F: gr.setdefault(F[k]['credito'],[]).append(str(o.index(k)+1))
    seen=[f"<li><b>{'Slide' if len(v)==1 else 'Slides'} {', '.join(v[:-1])+' e '+v[-1] if len(v)>1 else v[0]}:</b> {c}</li>" for c,v in gr.items()]
    w('fotos',f'''<section id="fotos" lang="pt-BR" data-transition="fade">
<div style="position:absolute;left:112px;top:72px;width:1696px"><h2>Créditos das fotos</h2>
<p style="font-size:26px;margin-top:12px">O número é o do slide. As fotos ilustram o tema. As dos hospitais da rede Ebserh estão inteiras; as outras foram recortadas.</p>
<ul style="font-size:28px;line-height:1.35;margin-top:36px;list-style:none;padding:0">{''.join(seen)}</ul></div>
<aside>Slide de apoio, não precisa mostrar. Mantenham no arquivo: as licenças das fotos pedem o crédito.</aside>
</section>
'''); o.append('fotos')
first={n:next(s[0] for s in S if s[1]==n) for n in SEC}
d={"v":5,"createdOnFiles":{"v":1,"at":"2026-12-25T04:10:00Z"},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},"title":"Centro Cirúrgico: versão para apresentar, com fotos","order":o,"cover":"capa","sections":{"s0":{"description":"Abertura","start":"capa"},**{f"s{n}":{"description":f"{n}. {SEC[n]}","start":first[n]} for n in SEC},"s7":{"description":"7. Conclusão e fontes","start":"conclusao"}},"faces":{"rubik":{"family":"Rubik","href":"https://fonts.googleapis.com/css2?family=Rubik:wght@400..700&display=swap"},"nunito-sans":{"family":"Nunito Sans","href":"https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400..800&display=swap"}},"designSystems":[]}
json.dump(d,open('project/deck.json','w'),ensure_ascii=False)
open('project/deck.css','w').write('''body{font-family:'Nunito Sans',Arial,sans-serif;color:#17353a;}
section{background:#f5f9f8;}
h1,h2{font-family:'Rubik',Arial,sans-serif;margin:0;}
p{margin:0;}
h2{font-size:64px;line-height:1.12;font-weight:600;color:#0f2f35;}
a{color:#0b6e69;}
.tema{font-size:30px;line-height:1.3;font-weight:700;color:#0b6e69;margin-bottom:20px;}
.chaves{font-size:42px;line-height:1.3;font-weight:600;margin:0;padding-left:44px;}
.chaves li{margin-bottom:18px;}
.lado{position:absolute;top:0;width:860px;height:1080px;box-sizing:border-box;padding:96px 72px 96px 96px;background:#f5f9f8;display:flex;flex-direction:column;justify-content:center;}
.faixa{position:absolute;left:0;top:720px;width:1920px;height:360px;box-sizing:border-box;padding:0 96px;background:#f5f9f8;display:flex;justify-content:space-between;align-items:center;}
''')
print(len(o),'slides')
