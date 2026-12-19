"""Reproduce the three AQG review figures and verify their numerical values."""
from math import cos, sin, pi, sqrt, log, log2, fsum
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def svg(name, title, desc, elements):
    out = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 230" data-layout-lint="strict" role="img">\n'
           f'<title>{title}</title><desc>{desc}</desc>\n'
           '<rect width="360" height="230" fill="#fff"/>\n'
           '<g font-family="sans-serif" font-size="13" fill="#172554">\n'
           + '\n'.join(elements) + '\n</g>\n</svg>\n')
    (ROOT / name).write_text(out, encoding='utf-8')


def label(x, y, s, align='start'):
    return f'<text x="{x}" y="{y}" text-anchor="{align}">{s}</text>'


def line(x1, y1, x2, y2, **kw):
    attrs = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in kw.items())
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" {attrs}/>'


def curve(points, group, name, color, width, dash=''):
    data = ' '.join(f'{x:.2f},{y:.2f}' for x, y in points)
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<polyline points="{data}" fill="none" stroke="{color}" stroke-width="{width}"'
            f'{d} data-series-group="{group}" data-series-label="{name}"/>')


def axes(ymax, yvalues, xmax, xvalues, xlabel, ylabel):
    x = lambda t: 48 + 284 * t / xmax
    y = lambda t: 184 - 140 * t / ymax
    a = [line(48,44,48,184,stroke='#334155'), line(48,184,332,184,stroke='#334155'), label(8,22,ylabel)]
    for v in yvalues:
        a += [line(43,y(v),48,y(v),stroke='#334155'), label(38,y(v)+4,f'{v:g}','end')]
    for v, s in xvalues:
        a += [line(x(v),184,x(v),189,stroke='#334155'), label(x(v),204,s,'middle')]
    a += [label(344,224,xlabel,'end')]
    return x, y, a


def focusing():
    # AQG10: r''=-r, r(0)=r'(0)=1; flat ingoing r=1-u.
    xmax = 3*pi/4
    x,y,a = axes(1.5,[0,0.5,1,1.5],xmax,[(0,'0'),(pi/4,'π/4'),(pi/2,'π/2'),(xmax,'3π/4')],'u','ρ')
    us = [xmax*k/32 for k in range(33)]
    values = [cos(u)+sin(u) for u in us]
    assert abs(values[-1]) < 1e-12
    assert abs(values[32//3] - sqrt(2)) < 0.01
    # RK4 for (r,p)'=(p,-r), compared with the closed form at each sample.
    r,p=1.,1.
    h=xmax/32
    for expected in values[1:]:
        k1=(p,-r); k2=(p+h*k1[1]/2,-r-h*k1[0]/2)
        k3=(p+h*k2[1]/2,-r-h*k2[0]/2); k4=(p+h*k3[1],-r-h*k3[0])
        r += h*(k1[0]+2*k2[0]+2*k3[0]+k4[0])/6
        p += h*(k1[1]+2*k2[1]+2*k3[1]+k4[1])/6
        assert abs(r-expected)<2e-6
    a += [curve([(x(u),y(max(0,v))) for u,v in zip(us,values)],'focus','shear','#1d4ed8',2.5),
          curve([(x(0),y(1)),(x(1),y(0))],'focus','flat','#b45309',2,'6 4'),
          line(95,18,115,18,stroke='#1d4ed8',stroke_width='2.5'),label(120,22,'cos u + sin u'),
          line(243,18,263,18,stroke='#b45309',stroke_width='2',stroke_dasharray='6 4'),label(268,22,'1 - u')]
    svg('focusing.svg','Focusing','The solid radius turns at pi/4 and vanishes at 3pi/4; the dashed incoming flat radius vanishes at u=1.',a)


def cutoff():
    # AQG36 at s=1: absolute sum A_N and modulus H_N of the t^3 coefficient.
    ns=[2**k for k in range(8)]
    absolute=[fsum(1/(2*j*j) for j in range(1,n+1)) for n in ns]
    harmonic=[fsum(1/j for j in range(1,n+1)) for n in ns]
    for n,a,h in zip(ns,absolute,harmonic):
        assert 0 < pi*pi/12-a <= 1/(2*n)
        assert log(n+1)<=h<=1+log(n)+1e-12
    x,y,a=axes(6,[0,2,4,6],7,[(0,'1'),(2,'4'),(4,'16'),(6,'64'),(7,'128')],'N (log₂)','sum')
    a += [curve([(x(log2(n)),y(v)) for n,v in zip(ns,absolute)],'cutoff','absolute','#1d4ed8',2.5),
          curve([(x(log2(n)),y(v)) for n,v in zip(ns,harmonic)],'cutoff','harmonic','#b45309',2,'6 4'),
          line(83,18,103,18,stroke='#1d4ed8',stroke_width='2.5'),label(108,22,'Σ 1/(2k²)'),
          line(226,18,246,18,stroke='#b45309',stroke_width='2',stroke_dasharray='6 4'),label(251,22,'Σ 1/k')]
    svg('cutoff.svg','Cutoff and coefficient','At s=1 the sum of moduli stays below pi squared over 12, while the magnitude of the cubic coefficient grows with the harmonic sum.',a)


def gram():
    # AQG44 v1=(1,0), v2=(0,1), v3=(1,1). Check eigenpairs directly.
    g=((1,0,1),(0,1,1),(1,1,2))
    pairs=[(0,(1,1,-1)),(1,(1,-1,0)),(3,(1,1,2))]
    for lam,v in pairs:
        assert tuple(sum(g[i][j]*v[j] for j in range(3)) for i in range(3))==tuple(lam*t for t in v)
    assert all(sum(a*b for a,b in zip(v,w))==0 for i,(_,v) in enumerate(pairs) for _,w in pairs[i+1:])
    x,y,a=axes(3.5,[0,1,2,3],4,[(1,'1'),(2,'2'),(3,'3')],'index','λ')
    for j,(lam,_) in enumerate(pairs,1):
        cx=x(j)
        if lam:
            a.append(f'<rect x="{cx-17}" y="{y(lam)}" width="34" height="{184-y(lam)}" fill="#1d4ed8"/>')
        else:
            a.append(f'<circle cx="{cx}" cy="184" r="3" fill="#1d4ed8"/>')
        a.append(label(cx,y(lam)-9,str(lam),'middle'))
    svg('gram.svg','Gram spectrum','Eigenvalues 0, 1 and 3. The single zero eigenvalue gives one null combination and rank two.',a)


if __name__ == '__main__':
    focusing(); cutoff(); gram()
    print('AQG review: all numerical and eigenpair checks passed')
