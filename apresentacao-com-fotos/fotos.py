import json,os,subprocess
U='Unsplash'
u=lambda alt,pos='50% 50%':dict(alt=alt,pos=pos,credito='Unsplash (licença Unsplash)')
F=dict(capa=u('Dois cirurgiões operam sob o foco cirúrgico'),conceito=u('Sala cirúrgica vazia, com mesa de operação e foco'),
rotina=u('Mãos digitam em um notebook ao lado de um estetoscópio'),podc=u('Profissionais de saúde conversam diante de um computador'),
areas=u('Recepção de um hospital, área de circulação livre'),ambientes=u('Sala de operação com mesa, foco e monitores'),
circulacao=u('Equipe com roupa privativa caminha por um corredor de hospital'),enfermagem=u('Profissional de enfermagem de uniforme e estetoscópio'),
medicos=u('Cirurgião com touca e máscara durante uma operação'),lideranca=u('Equipe cirúrgica em círculo sob o foco, vista de baixo'),
conferencia=u('Seringa aspira medicamento de um frasco'),estoque=u('Farmacêutico confere uma embalagem entre prateleiras'),
checklist=u('Equipe cirúrgica reunida ao redor do paciente'),transferencia=u('Leito hospitalar com grades e monitor'),
erros=u('Radiografia de uma mão no negatoscópio'),biosseguranca=u('Mãos calçam luvas de procedimento'),
protocolos=u('Equipe em sala cirúrgica cercada de monitores'),comunicacao=u('Dois profissionais trabalham juntos em uma cirurgia'),
conclusao=u('Cirurgiã de touca verde durante uma operação'))
json.dump(F,open('fotos_base.json','w'),ensure_ascii=False,indent=1)
