import json,os,subprocess,glob
db={int(k):v for k,v in json.load(open('db.json')).items()}; NAV=json.load(open('fotos_base.json')); F={}
W=dict(c=(1920,1080),lado=(1060,1080))
UH=lambda i,g='center':('uh',i,g); C=lambda i,g='center':('co',i,g); G=lambda i:('gv',i,None)
P=dict(capa=[UH('1551601651')],conceito=[UH('1551076805')],rotina=[UH('1599045118108')],podc=[UH('1666214280557','east')],
integracao=[G('g19')],areas=[UH('1519494026892')],ambientes=[UH('1516549655169')],srpa=[C(174),C(177),UH('1580281657702')],
circulacao=[UH('1516841273335')],enfermagem=[UH('1584432810601')],dupla=[G('g13')],medicos=[UH('1551190822')],lideranca=[UH('1579684385127')],
preparo=[G('g4')],conferencia=[C(164),UH('1584308666744')],estoque=[UH('1580281658626','north')],desperdicio=[G('g20')],
recepcao=[UH('1631217868264')],assistencia=[C(134),UH('1516574187841')],checklist=[UH('1579684453423')],transferencia=[UH('1538108149393')],
erros=[C(117,'east'),UH('1504813184591','east')],biosseguranca=[C(170),UH('1584820927498')],protocolos=[UH('1504439468489')],comunicacao=[UH('1581595220892','north')],conclusao=[UH('1571772996211')])
ALT={'assistencia':'Profissional de touca e máscara durante uma operação','srpa':'Leitos com monitores','g19':'Autoclaves da CME do HC-UFG, em Goiânia','g13':'Equipe prepara a sala de cirurgia no Huap-UFF, em Niterói','g4':'Sala cirúrgica pronta no HU-Unifap, em Macapá','g20':'Área de montagem de materiais da CME do HC-UFG',
174:'Sala de recuperação pós-anestésica com leitos e monitores',177:'Sala de recuperação pós-anestésica',146:'Profissionais preparam material cirúrgico para esterilizar',169:'Pulseira de identificação no pulso de um paciente',134:'Profissional de saúde cuida de um paciente em leito',81:'Sala de cirurgia equipada, em Lusaka, Zâmbia',117:'Instrumentos cirúrgicos sendo recolhidos após a cirurgia',164:'Profissional organiza instrumentos cirúrgicos',170:'Mãos com luvas cirúrgicas','1599045118108':'Profissional de touca e avental cirúrgico trabalha diante de monitores','1584308666744':'Cartelas de comprimidos','1504813184591':'Equipe cirúrgica ao lado da mesa de instrumentos','1631217868264':'Profissional de saúde conversa com paciente','1516574187841':'Suporte com soro','1538108149393':'Enfermaria com leitos arrumados','1580281657702':'Leito hospitalar com grades e monitor','1581056771107':'Profissional conversa com paciente sentada no leito'}
L=lambda u,t:f'<a href="{u}">{t}</a>'
GB='https://www.gov.br/hubrasil/pt-br/'
CR={'g19':L(GB+'hospitais-universitarios/regiao-centro-oeste/hc-ufg/comunicacao/noticias/centro-de-material-e-esterilizacao-do-hc-ufg-passa-a-funcionar-em-novo-espaco-no-edificio-de-internacao','HC-UFG/Ebserh, gov.br')+' (CC BY-ND 3.0)','g20':L(GB+'hospitais-universitarios/regiao-centro-oeste/hc-ufg/comunicacao/noticias/centro-de-material-e-esterilizacao-do-hc-ufg-passa-a-funcionar-em-novo-espaco-no-edificio-de-internacao','HC-UFG/Ebserh, gov.br')+' (CC BY-ND 3.0)','g13':L(GB+'hospitais-universitarios/regiao-sudeste/huap-uff/comunicacao/noticias/huap-uff-abre-novo-centro-cirurgico-no-ambulatorio','Huap-UFF/Ebserh, gov.br')+' (CC BY-ND 3.0)','g4':L(GB+'comunicacao/noticias/hospital-da-rede-ebserh-no-amapa-inaugurou-unidade-de-bloco-cirurgico-nesta-sexta-feira-10','HU-Unifap/Ebserh, gov.br')+' (CC BY-ND 3.0)'}
CHEIA={'conceito','ambientes','enfermagem','assistencia','comunicacao'}
ok=lambda f:os.path.exists(f) and subprocess.run(['identify',f],capture_output=True).returncode==0
for k,op in P.items():
    for t,i,g in op:
        f={'uh':lambda:(glob.glob(f'uh/{i}*.jpg') or [''])[0],'co':lambda:f'gr/{i}.jpg','gv':lambda:f'gv/{i}.jpg'}[t]()
        if not ok(f): continue
        o=f'fotos/{k}.jpg'
        if t=='gv': a=['-resize','1600x1600>']
        elif k in CHEIA: a=['-resize','1920x720^','-gravity',g,'-extent','1920x720']
        else: a=['-resize','1300x1325^','-gravity',g,'-extent','1300x1325']
        subprocess.run(['convert',f,'-auto-orient',*a,'-strip','-quality','84',o],check=True)
        w,h=map(int,subprocess.run(['identify','-format','%w %h',o],capture_output=True,text=True).stdout.split())
        cr=CR.get(i) or (L('https://unsplash.com/license','Unsplash')+' (licença Unsplash)' if t=='uh' else f"{db[i]['art'].replace('Photo: ','').replace('U.S. Navy photo by ','')[:60].strip('. ')}, {L(db[i]['page'],'Wikimedia Commons')} ({db[i]['lic'].replace('Public domain','domínio público')})")
        F[k]=dict(alt=ALT.get(i) or (NAV.get(k) or {'alt':ALT.get(k,'')})['alt'],pos='50% 50%',credito=cr,w=w,h=h,nd=t=='gv',src=f'{t}/{i}'); break
    else: print('SEM FOTO',k)
json.dump(F,open('fotos.json','w'),ensure_ascii=False,indent=1); print({k:v['src'] for k,v in F.items()})
