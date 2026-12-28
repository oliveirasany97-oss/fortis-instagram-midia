"""Reel VERBA DE COMPRA (30/12). Exemplo ilustrativo: 210 + 450 - 500 - 40 = 120 mil."""
import asyncio,os,subprocess,sys
sys.path.insert(0,'../gerador')
import gerador as G
from playwright.async_api import async_playwright
assert 210+450-500-40==120
def sh(c):
    r=subprocess.run(c,shell=True,capture_output=True,text=True)
    if r.returncode: raise SystemExit(r.stderr[-1500:])
CSS='''body{margin:0;background:transparent!important}.ov{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Mont;color:#fff}
.gb{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(0deg,rgba(14,31,57,.94),rgba(14,31,57,.65) 50%,rgba(14,31,57,0))}
.dim{position:absolute;inset:0;background:rgba(14,31,57,.42)}
.leg{position:absolute;left:70px;right:140px;top:1235px;text-align:center;font-family:Osw;font-weight:700;text-transform:uppercase;font-size:68px;line-height:1.12;text-shadow:0 4px 18px rgba(0,0,0,.85)}
.leg b,.gancho b{color:#D9B579}.gancho{position:absolute;left:60px;right:60px;top:1110px;text-align:center;font-family:Osw;font-weight:700;text-transform:uppercase;font-size:104px;line-height:1.06;text-shadow:0 5px 22px rgba(0,0,0,.95)}
.p{position:absolute;left:70px;right:140px;top:330px;background:rgba(14,31,57,.95);border:3px solid #D9B579;border-radius:26px;padding:34px 40px 30px}
.p h4{margin:0 0 20px;font-family:Osw;font-size:46px;letter-spacing:2px;color:#D9B579;text-align:center}
.r{display:flex;align-items:center;height:104px;border-top:1px solid rgba(217,181,121,.28);font-weight:600;font-size:36px;line-height:1.15}.r s{text-decoration:none;font-family:Osw;font-size:58px;color:#D9B579;width:62px}.r em{font-style:normal;margin-left:auto;font-family:Osw;font-size:52px;white-space:nowrap}.r.off{visibility:hidden}
.r.on{background:linear-gradient(90deg,rgba(217,181,121,.16),transparent)}
.t{display:flex;align-items:center;margin-top:14px;height:120px;border-radius:16px;background:#D9B579;color:#0E1F39;padding:0 26px;font-family:Osw;font-weight:700;font-size:46px}.t em{font-style:normal;margin-left:auto;font-size:70px}.t.off{visibility:hidden}
.ex{text-align:center;margin-top:18px;font-weight:600;font-size:25px;letter-spacing:3px;color:#c4ccda}'''
R=[('+','Custo do que vai vender','210 mil'),('+','Estoque desejado','450 mil'),('−','Estoque atual','500 mil'),('−','Pedidos que vão chegar','40 mil')]
def painel(n,v=0,tot=False,ex=False):
    h='<div class="dim"></div><div class="p"><h4>VERBA DE COMPRA</h4>'
    for i,(s,a,b) in enumerate(R):
        c='off' if i>=n else ('on' if (i==n-1 and not ex) or (ex and not tot and i==v-1) else '')
        h+=f'<div class="r {c}"><s>{s}</s><span>{a}</span><em>{"R$ "+b if i<v else ""}</em></div>'
    return h+f'<div class="t {"" if tot else "off"}">PODE COMPRAR<em>R$ 120 mil</em></div><div class="ex" style="visibility:{"visible" if ex else "hidden"}">EXEMPLO ILUSTRATIVO</div></div>'
O=[(0,2.9,'QUANTO SUA LOJA<br>PODE <b>COMPRAR<br>EM JANEIRO?</b>','gancho',''),(2.9,6.24,'ESSA CONTA SE FAZ <b>ANTES</b><br>DE O REPRESENTANTE CHEGAR','leg',''),
(6.24,9.84,'O CUSTO DO QUE VOCÊ<br><b>ESPERA VENDER</b> NO MÊS','leg',painel(1)),(9.84,13.04,'SOME O ESTOQUE QUE<br><b>QUER TER NO FIM DE JANEIRO</b>','leg',painel(2)),
(13.04,15.36,'TIRE O ESTOQUE QUE<br>VOCÊ <b>JÁ TEM</b>','leg',painel(3)),(15.36,18.1,'E OS PEDIDOS QUE AINDA<br><b>VÃO CHEGAR</b>','leg',painel(4)),
(18.1,19.2,'NUM <b>EXEMPLO</b>','leg',painel(4,0,False,True)),(19.2,20.8,'<b>210 MIL</b>','leg',painel(4,1,False,True)),(20.8,23.0,'MAIS <b>450</b>','leg',painel(4,2,False,True)),
(23.0,24.32,'MENOS <b>500</b>','leg',painel(4,3,False,True)),(24.32,25.56,'MENOS <b>40</b>','leg',painel(4,4,False,True)),
(25.56,28.92,'A VERBA DE COMPRA É DE<br><b>R$ 120 MIL</b>','leg',painel(4,4,True,True)),(28.92,31.56,'PASSOU DISSO,<br><b>O CAIXA VIRA ESTOQUE</b>','leg','')]
T0=31.56;FIM=37.5
CTA=f'''<img class="logo" src="{G.A}/logo.png" style="top:270px;width:300px">
<div class="titulo" style="position:absolute;top:720px;left:70px;right:70px;text-align:center;font-family:Osw;font-weight:700;font-size:90px;line-height:1.08"><div class="branco">SUA LOJA JÁ DEFINIU</div><div class="metal">A VERBA DE JANEIRO?</div></div>
<div style="position:absolute;top:1030px;left:0;right:0;text-align:center;font-family:Mont;font-weight:700;font-size:44px;color:#D9B579">Salve e faça a conta antes do pedido</div>
<div style="position:absolute;top:1125px;left:0;right:0;text-align:center;font-family:Mont;font-weight:500;font-size:36px;color:#c4ccda">@fortismatcon.oficial</div>
<div class="rodape" style="position:absolute;top:1300px;left:0;right:0;font-size:25px">FORTÍS SOLUÇÕES MATCON</div>'''
async def render():
    async with async_playwright() as p:
        b=await p.chromium.launch();pg=await b.new_page(viewport={'width':1080,'height':1920})
        L=[(f'o{i}',f'<div class="ov"><div class="gb"></div>{P}<div class="{c}">{t}</div></div>',True) for i,(_,_,t,c,P) in enumerate(O)]
        L.append(('cta',f'<div class="arte" style="width:1080px;height:1920px">{G.fundo(1080,1920,1.3)}{CTA}</div>',False))
        for n,h,tr in L:
            open('t.html','w').write(f'<!doctype html><meta charset=utf-8><style>{G.CSS_BASE}{CSS}</style>{h}')
            await pg.goto('file://'+os.path.abspath('t.html'));await pg.evaluate('document.fonts.ready');await pg.wait_for_timeout(250)
            await pg.screenshot(path=n+'.png',omit_background=tr)
        await b.close()
asyncio.run(render())
# clipe, de, ate, ini, fim, zoom, (cx,cy)
S=[('A.mp4',0,5,0,6.24,1,.5,.5),('B.mp4',0,5,6.24,13.04,1,.5,.5),('A.mp4',0,4.2,13.04,18.1,1.6,.25,.75),('B.mp4',1,5,18.1,23.0,1.35,.5,.35),('A.mp4',.6,5,23.0,28.92,1.35,.2,.45),('B.mp4',3,5,28.92,T0,1.12,.5,.4)]
V=[]
for i,(c,a,b,t0,t1,z,cx,cy) in enumerate(S):
    n=round(t1*30)-round(t0*30);k=(n/30)/(b-a);w=int(1080*z)//2*2;h=int(1920*z)//2*2
    vf=f"trim={a}:{b},setpts={k:.4f}*(PTS-STARTPTS),"+("minterpolate=fps=30:mi_mode=blend" if k>1.1 else "fps=30")+f",scale={w}:{h}:flags=lanczos,crop=1080:1920:(iw-1080)*{cx}:(ih-1920)*{cy},tpad=stop_mode=clone:stop=30,format=yuv420p"
    sh(f'ffmpeg -y -i {c} -vf "{vf}" -frames:v {n} -r 30 -an -c:v libx264 -crf 14 s{i}.mp4');V.append(f's{i}.mp4')
n=round(FIM*30)-round(T0*30)
sh(f'''ffmpeg -y -loop 1 -framerate 30 -i cta.png -vf "zoompan=z='min(1+0.0004*on,1.04)':d=1:x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':s=1080x1920:fps=30,format=yuv420p" -frames:v {n} -c:v libx264 -crf 14 s9.mp4''');V.append('s9.mp4')
open('l.txt','w').write(''.join(f"file '{v}'\n" for v in V));sh('ffmpeg -y -f concat -safe 0 -i l.txt -c copy v.mp4')
ins=' '.join(f'-i o{i}.png' for i in range(len(O)));f=[];u='0:v'
for i,(a,b,*_) in enumerate(O): f.append(f"[{u}][{i+1}:v]overlay=0:0:enable='gte(t,{a})*lt(t,{b})'[x{i}]");u=f'x{i}'
sh(f'''ffmpeg -y -i v.mp4 {ins} -i voz-orig.mp3 -filter_complex "{';'.join(f)};[{len(O)+1}:a]highpass=f=60,apad,atrim=0:{FIM},loudnorm=I=-14:TP=-1.5:LRA=8[a]" -map "[{u}]" -map "[a]" -t {FIM} -c:v libx264 -crf 19 -preset slow -pix_fmt yuv420p -ar 44100 -c:a aac -b:a 160k -movflags +faststart Fortis-reel-verba-de-compra.mp4''')
