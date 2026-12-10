import math
def h2rgb(h): return [int(h[i:i+2],16)/255 for i in (1,3,5)]
def lin(v): return v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4
def gam(v): return 12.92*v if v<=0.0031308 else 1.055*v**(1/2.4)-0.055
def L(h):
    r,g,b=[lin(x) for x in h2rgb(h)]; return .2126*r+.7152*g+.0722*b
def cr(a,b): return (max(L(a),L(b))+.05)/(min(L(a),L(b))+.05)
def oklch(h):
    r,g,b=[lin(x) for x in h2rgb(h)]
    l=(0.4122214708*r+0.5363325363*g+0.0514459929*b)**(1/3); m=(0.2119034982*r+0.6806995451*g+0.1073969566*b)**(1/3); s=(0.0883024619*r+0.2817188376*g+0.6299787005*b)**(1/3)
    Lk=0.2104542553*l+0.7936177850*m-0.0040720468*s; a=1.9779984951*l-2.4285922050*m+0.4505937099*s; bb=0.0259040371*l+0.7827717662*m-0.8086757660*s
    return Lk, math.hypot(a,bb), math.degrees(math.atan2(bb,a))%360
def hexo(Lk,C,H):
    a=C*math.cos(math.radians(H)); b=C*math.sin(math.radians(H))
    l=(Lk+0.3963377774*a+0.2158037573*b)**3; m=(Lk-0.1055613458*a-0.0638541728*b)**3; s=(Lk-0.0894841775*a-1.2914855480*b)**3
    r=4.0767416621*l-3.3077115913*m+0.2309699292*s; g=-1.2684380046*l+2.6097574011*m-0.3413193965*s; bl=-0.0041960863*l-0.7034186147*m+1.7076147010*s
    return '#'+''.join(f'{round(max(0,min(1,gam(max(0,x))))*255):02x}' for x in (r,g,bl))
def gray(h):
    y=round(gam(L(h))*255); return f'#{y:02x}{y:02x}{y:02x}'
