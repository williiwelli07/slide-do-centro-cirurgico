B='#1d4e9e';D='#12326b';P='#dce7f8';W='#f8fafe';Y='#ffc93c';M='#93b2e2'
SK=['#c98f6b','#8d5a3b','#e9b993']
def r(x,y,w,h,f,rx=0,st=None,sw=0,ex=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}"'+(f' stroke="{st}" stroke-width="{sw}"' if st else '')+f' {ex}/>'
def c(x,y,q,f,st=None,sw=0): return f'<circle cx="{x}" cy="{y}" r="{q}" fill="{f}"'+(f' stroke="{st}" stroke-width="{sw}"' if st else '')+'/>'
def p(d,f='none',st=None,sw=0,ex=''): return f'<path d="{d}" fill="{f}"'+(f' stroke="{st}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"' if st else '')+f' {ex}/>'
def g(t,*a): return f'<g transform="{t}">'+''.join(a)+'</g>'
def person(x,y,s,sk,cap,body,neck=None):
    k=SK[sk]
    return g(f'translate({x} {y}) scale({s})',
      p('M-130 0V-80Q-130 -168 -44 -176H44Q130 -168 130 -80V0Z',body),
      p('M-34 -178H34L0 -118Z',k), r(-24,-206,48,40,k),
      c(0,-250,62,k), p('M-67 -254C-70 -346 70 -346 67 -254Q0 -284 -67 -254Z',cap),
      p('M-60 -240Q0 -256 60 -240Q58 -186 0 -184Q-58 -186 -60 -240Z',W,M,4),
      c(-23,-257,5.5,'#14233f'),c(23,-257,5.5,'#14233f'))
def lamp(x,y,s,f,st): return g(f'translate({x} {y}) scale({s})',p('M0 -160V-40',None or 'none',st,14),p('M-130 0Q-120 -62 0 -62Q120 -62 130 0Z',f,st,8),r(-140,-6,280,24,Y,12))
def monitor(x,y,w,h,st): 
    return r(x,y,w,h,D,18,st,10)+p(f'M{x+24} {y+h*.55}h{w*.2}l{w*.06} {-h*.28}l{w*.09} {h*.5}l{w*.07} {-h*.22}h{w*.3}','none',Y,9)
def bed(x,y,st,sheet,sk=0):
    return g(f'translate({x} {y})',r(0,60,500,34,st,12),p('M20 60L-10 -50L20 -58L64 60Z',st),
      r(14,-26,110,60,W,26,M,4,'transform="rotate(-8 70 0)"'),c(92,-34,44,SK[sk]),p('M48 -42C50 -100 136 -100 136 -42Q92 -60 48 -42Z',M),
      p('M120 60V10Q130 -34 200 -34H420Q486 -34 486 30V60Z',sheet),
      p('M230 58V-2H400V58M286 -2V58M343 -2V58','none',B if sheet==M else M,9),
      p('M70 94V160M430 94V160','none',st,14),c(70,176,20,st),c(430,176,20,st))
def scissors(t,col): return g(t,p('M-14 0L30 -170M14 0L-30 -170','none',col,14),c(-30,36,34,'none',col,13),c(30,36,34,'none',col,13),c(0,-54,8,col))
def check(x,y,s,col,w=16): return p(f'M{x-26*s} {y}l{18*s} {20*s}l{36*s} {-42*s}','none',col,w)
def arrow(x1,y1,x2,y2,col,w=12):
    import math
    a=math.atan2(y2-y1,x2-x1);h=w*2.2
    q=lambda t:(x2-h*math.cos(a+t),y2-h*math.sin(a+t))
    u=q(.6);v=q(-.6)
    return p(f'M{x1} {y1}L{x2} {y2}M{u[0]:.0f} {u[1]:.0f}L{x2} {y2}L{v[0]:.0f} {v[1]:.0f}','none',col,w)
