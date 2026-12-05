"""De loja em loja 02 — Balanço Nova, 12 horas depois (05/12/2026). Uso: python3 montar2.py [musica.mp3]"""
import asyncio, os, subprocess, sys
sys.path.insert(0, '/home/claude/fortis-instagram-midia/gerador')
import gerador as G
from playwright.async_api import async_playwright

W, H = 1080, 1920
B = '/mnt/user-data/uploads/439166.mp4'
T = os.path.abspath('tmp'); os.makedirs(T, exist_ok=True)
VOZ = os.path.abspath('voz.mp3'); MUS = sys.argv[1] if len(sys.argv) > 1 else None
FIM = 37.6; CARD = 3.6

def sh(c):
    r = subprocess.run(c, shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    if r.returncode: raise SystemExit(r.stderr[-2000:])

# (início no reel, fonte, início na fonte)
CORTES = [(0.00, B, 0.0), (2.0, B, 3.0), (3.85, B, 12.6), (8.6, B, 18.0), (10.9, B, 20.3),
          (12.9, B, 33.0), (15.9, B, 22.5), (18.0, B, 45.2), (21.55, B, 5.0), (24.1, B, 24.5),
          (27.9, B, 48.8), (31.9, B, 6.0), (33.8, B, 39.9)]

LEG = [(3.85, 6.4, 'CADA PALETE CONTADO<br>GANHA A ETIQUETA:'),
       (6.4, 8.6, '<b>CONTADO.<br>COLETADO.</b>'),
       (8.6, 10.75, 'NADA É CONTADO<br><b>DUAS VEZES.</b>'),
       (10.75, 12.7, 'NADA FICA<br><b>PARA TRÁS.</b>'),
       (12.7, 15.7, 'CABO, PISO,<br>TINTA, FERRAGEM.'),
       (15.7, 17.8, 'TUDO PASSA PELA<br>MÃO DE ALGUÉM.'),
       (17.8, 21.35, 'NO ESCRITÓRIO, A EQUIPE<br><b>CONFERE CADA CONTAGEM.</b>'),
       (21.35, 23.95, 'BALANÇO NÃO É<br>CONTAR CAIXA.'),
       (23.95, 27.85, 'NÚMERO DO SISTEMA =<br><b>NÚMERO DA PRATELEIRA.</b>'),
       (27.85, 32.0, 'EM <b>2027</b>, ESTOQUE ERRADO<br>VIRA <b>PREÇO ERRADO.</b>'),
       (32.0, 33.6, 'E <b>IMPOSTO ERRADO.</b>'),
       (33.6, 35.95, 'FORTÍS SOLUÇÕES MATCON'),
       (35.95, FIM, 'DE LOJA EM LOJA.')]

CSS = """body{margin:0;background:transparent!important}
.ov{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Mont,sans-serif;color:#fff}
.scrim{position:absolute;left:0;right:0;top:1110px;height:380px;background:linear-gradient(180deg,rgba(14,31,57,0) 0%,rgba(14,31,57,.62) 30%,rgba(14,31,57,.62) 72%,rgba(14,31,57,0) 100%)}
.topo{position:absolute;left:0;right:0;top:0;height:330px;background:linear-gradient(180deg,rgba(14,31,57,.85),rgba(14,31,57,0))}
.serie{position:absolute;left:0;right:0;top:150px;text-align:center;font-weight:700;letter-spacing:9px;color:var(--gold);font-size:28px}
.serie img{height:54px;vertical-align:middle;margin-right:18px}
.leg{position:absolute;left:80px;right:140px;top:1180px;text-align:center;font-family:Osw;font-weight:700;font-size:74px;line-height:1.08;text-shadow:0 4px 18px rgba(0,0,0,.75)}
.leg b{color:var(--gold)}
.chip{position:absolute;left:0;right:0;top:232px;text-align:center}
.chip span{display:inline-block;border:2px solid var(--gold);border-radius:40px;padding:10px 30px;background:rgba(14,31,57,.88);font-weight:700;letter-spacing:4px;font-size:24px;color:var(--gold)}
.sig{position:absolute;left:0;right:140px;top:1500px;text-align:center;font-weight:600;letter-spacing:9px;color:var(--gold);font-size:20px;text-shadow:0 2px 8px rgba(0,0,0,.8)}
.gancho{position:absolute;left:60px;right:120px;top:640px;text-align:center;font-family:Osw;font-weight:700;font-size:150px;line-height:.98;filter:drop-shadow(0 8px 24px rgba(0,0,0,.85))}
.gancho2{position:absolute;left:60px;right:120px;top:960px;text-align:center;font-family:Osw;font-weight:700;font-size:96px;line-height:1;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.9)}
"""

def ov(corpo): return f'<div class="ov">{corpo}</div>'
SERIE = f'<div class="topo"></div><div class="serie"><img src="{G.A}/emblema.png">DE LOJA EM LOJA</div>'
CHIP = '<div class="chip"><span>BALANÇO · PARTE 2</span></div>'
SIG = '<div class="sig">FORTÍS SOLUÇÕES MATCON</div>'

PECAS = {
    'serie': ov(SERIE + SIG),
    'chip': ov(CHIP),
    'g1': ov('<div class="gancho metal">12 HORAS<br>DEPOIS.</div>'),
    'g2': ov('<div class="gancho metal">12 HORAS<br>DEPOIS.</div><div class="gancho2">NINGUÉM<br>FOI EMBORA.</div>'),
}
for i, (_, _, t) in enumerate(LEG):
    PECAS[f'l{i}'] = ov(f'<div class="scrim"></div><div class="leg">{t}</div>')

CTA = f'''<div class="arte" style="width:{W}px;height:{H}px">{G.fundo(W, H, .80)}
<img class="logo" src="{G.A}/logo.png" style="top:250px;width:330px">
<div class="kicker" style="top:760px;font-size:26px">DE LOJA EM LOJA</div>
<div style="position:absolute;left:70px;right:70px;top:830px;text-align:center;font-family:Osw;font-weight:700;font-size:90px;line-height:1.02" class="metal">O SEU SISTEMA<br>BATE COM A<br>PRATELEIRA?</div>
<div style="position:absolute;left:90px;right:90px;top:1150px;text-align:center;font-weight:500;font-size:38px;line-height:1.4;color:#e9edf5">Se a resposta é "acho que sim",<br>já é hora do balanço.</div>
<div style="position:absolute;left:0;right:0;top:1300px;text-align:center"><span style="display:inline-block;border:2px solid var(--gold);border-radius:22px;padding:20px 44px;background:rgba(10,22,42,.85);font-family:Osw;font-weight:700;font-size:52px;color:var(--gold);letter-spacing:1px">SALVE ESTE VÍDEO</span></div>
<div style="position:absolute;left:0;right:0;top:1440px;text-align:center;font-weight:600;font-size:32px;color:#e9edf5">e mande para quem cuida do seu estoque</div>
</div>'''

async def render():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={'width': W, 'height': H})
        itens = [(k, v, True) for k, v in PECAS.items()] + [('cta', CTA, False)]
        for nome, html, transp in itens:
            f = os.path.join(T, nome + '.html')
            extra = CSS if transp else ''
            open(f, 'w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{G.CSS_BASE}{extra}</style></head><body>{html}</body></html>')
            await pg.goto('file://' + f); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(250)
            await pg.screenshot(path=os.path.join(T, nome + '.png'), omit_background=transp)
        await b.close()

asyncio.run(render())

# 1) cortes de vídeo: estabilização leve + cor
partes = []
for i, (t0, src, s0) in enumerate(CORTES):
    t1 = CORTES[i + 1][0] if i + 1 < len(CORTES) else FIM
    d = t1 - t0; o = os.path.join(T, f'c{i:02d}.mp4'); partes.append(o)
    zc = f"scale=1166:2074,crop={W}:{H}"
    sh(f"ffmpeg -y -ss {s0} -t {d + 0.05:.3f} -i {src} -an -vf \"deshake=rx=48:ry=48,{zc},"
       f"eq=contrast=1.07:saturation=1.10:brightness=0.01,unsharp=5:5:0.6,fps=30,setsar=1,trim=duration={d:.3f}\" "
       f"-c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p {o}")
open(os.path.join(T, 'l.txt'), 'w').write(''.join(f"file '{p}'\n" for p in partes))
base = os.path.join(T, 'base.mp4')
sh(f"ffmpeg -y -f concat -safe 0 -i {T}/l.txt -c copy {base}")

# 2) sobreposições
ent = [('serie', 3.85, FIM), ('chip', 3.85, 21.35), ('g1', 0.0, 2.0), ('g2', 2.0, 3.85)] + \
      [(f'l{i}', a, z) for i, (a, z, _) in enumerate(LEG)]
inputs = ' '.join(f"-i {T}/{n}.png" for n, _, _ in ent)
fc, last = [], '[0:v]'
for k, (n, a, z) in enumerate(ent):
    out = f'[v{k}]'; fc.append(f"{last}[{k + 1}:v]overlay=0:0:enable='between(t,{a},{z - 0.001})'{out}"); last = out
fc.append(f"{last}format=yuv420p[o]")
v1 = os.path.join(T, 'v1.mp4')
sh(f"ffmpeg -y -i {base} {inputs} -filter_complex \"{';'.join(fc)}\" -map \"[o]\" -c:v libx264 -crf 19 -preset veryfast {v1}")

# 3) card final + junção
v2 = os.path.join(T, 'v2.mp4')
sh(f"ffmpeg -y -loop 1 -t {CARD} -i {T}/cta.png -vf \"fps=30,zoompan=z='1+0.0008*on':d=1:s={W}x{H}:fps=30,fade=in:st=0:d=0.35,format=yuv420p\" -c:v libx264 -crf 19 -preset veryfast {v2}")
open(os.path.join(T, 'l2.txt'), 'w').write(f"file '{v1}'\nfile '{v2}'\n")
vid = os.path.join(T, 'vid.mp4'); sh(f"ffmpeg -y -f concat -safe 0 -i {T}/l2.txt -c copy {vid}")
TOT = FIM + CARD

# 4) áudio: voz + música baixa (ducking)
if MUS:
    af = (f"[1:a]aresample=44100,volume=1.0,apad=whole_dur={TOT}[vz];"
          f"[2:a]aresample=44100,atrim=0:{TOT},volume=0.20,afade=in:d=0.6,afade=out:st={TOT - 1.6}:d=1.6[m0];"
          f"[vz]asplit[vz1][vz2];[m0][vz2]sidechaincompress=threshold=0.04:ratio=6:attack=20:release=400[md];"
          f"[vz1][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[a]")
    sh(f"ffmpeg -y -i {vid} -i {VOZ} -i {MUS} -filter_complex \"{af}\" -map 0:v -map \"[a]\" -c:v copy -c:a aac -b:a 192k -ar 44100 -t {TOT} -movflags +faststart saida.mp4")
else:
    sh(f"ffmpeg -y -i {vid} -i {VOZ} -filter_complex \"[1:a]apad=whole_dur={TOT},loudnorm=I=-14:TP=-1.5:LRA=9[a]\" -map 0:v -map \"[a]\" -c:v copy -c:a aac -b:a 192k -ar 44100 -t {TOT} -movflags +faststart saida.mp4")
print('ok', TOT)
