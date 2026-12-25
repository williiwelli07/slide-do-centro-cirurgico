import json,hashlib,glob,os
m=dict(l.split() for l in open('sha.txt') if l.strip()); u={}; falta=[]
for f in sorted(glob.glob('fotos/*.jpg')):
    k=os.path.basename(f)[:-4]; h=hashlib.sha256(open(f,'rb').read()).hexdigest()[:8]
    if h in m: u[k]='/_blob/'+m[h]
    else: falta.append(k)
json.dump(u,open('urls.json','w')); print(len(u),'ok; falta enviar:',falta)
