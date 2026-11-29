"""REPLAY DA LOJA — versão com PERSONAGEM REAL (28/11/2026).

Mudanças em relação ao replay01/02 (boneco 3D):
- Cenas fotorrealistas (Kling 2.6 Pro 9:16, 5 s, sem áudio) + o Sâny de verdade (imagem base aprovada por ele em 28/11)
  explicando a conta.
- Reel de ~50 s no formato estratégico: gancho com R$ nos 3 primeiros segundos, erro, PAUSA congelada
  "Comenta onde foi o erro antes do replay", REPLAY ampliado com HUD de prejuízo, consequência, conta (EXEMPLO
  ILUSTRATIVO) com o Sâny, jeito certo, pergunta + direct.
- Rótulos (tags) ficam logo acima da legenda (top ~1090) para não cobrir rostos reais.

Uso: ver replay03.py.
"""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from replaykit import Replay, G, sh, dur  # noqa: F401

TAG_TOP = 1085


def tag(txt, cls='', top=TAG_TOP):
    return f'<div class="tag" style="top:{top}px"><span class="{cls}">{txt}</span></div>'


def hud_dinheiro(titulo, linhas, top=330):
    """Placar de prejuízo. linhas: [(rótulo, valor, pct, cor)]"""
    corpo = ''.join(
        f'<div class="l"><span>{a}</span><span style="color:{c}">{d}</span></div>'
        f'<div class="b"><i style="width:{p}%;background:{c}"></i></div>' for a, d, p, c in linhas)
    return f'<div class="hud" style="top:{top}px"><h4>{titulo}</h4>{corpo}</div>'


def selo_exemplo(top=300):
    return (f'<div style="position:absolute;top:{top}px;left:0;right:140px;text-align:right">'
            f'<span style="display:inline-block;background:rgba(10,22,42,.9);border:2px solid #D9B579;color:#D9B579;'
            f'font-weight:700;letter-spacing:3px;font-size:22px;padding:8px 16px;border-radius:10px">EXEMPLO ILUSTRATIVO</span></div>')


def pausa_html():
    return ('<div style="position:absolute;left:0;right:140px;top:700px;text-align:center">'
            '<span style="display:inline-block;background:rgba(200,32,45,.95);color:#fff;font-family:Osw;font-weight:700;'
            'font-size:72px;letter-spacing:2px;padding:14px 40px;border-radius:18px">⏸ PAUSA</span></div>')


def congelar(clipe, saida, segundos=3.0):
    """Último quadro do clipe parado (com zoom leve) — usado na PAUSA antes do replay."""
    png = saida.replace('.mp4', '.png')
    sh(f"ffmpeg -y -sseof -0.15 -i '{clipe}' -frames:v 1 '{png}'")
    sh(f"ffmpeg -y -loop 1 -t {segundos:.2f} -i '{png}' -vf \"fps=30,scale=1080:1920:force_original_aspect_ratio=increase,"
       f"crop=1080:1920,zoompan=z='min(1+0.0012*on,1.08)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=30,"
       f"format=yuv420p\" -c:v libx264 -crf 17 '{saida}'")
    return saida


def zoom_crop(clipe, fator=0.78, desce=0.10):
    """Recorte (w,h,x,y) para o REPLAY ampliado, em pixels do clipe de origem."""
    out = subprocess.run(f"ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 '{clipe}'",
                         shell=True, capture_output=True, text=True).stdout.strip().split(',')
    w, h = int(out[0]), int(out[1])
    cw, ch = int(w * fator) // 2 * 2, int(h * fator) // 2 * 2
    x = (w - cw) // 2
    y = min(h - ch, int((h - ch) * 0.5 + h * desce * 0.5))
    return (cw, ch, x, y)


def cta_html(kicker, linha1, linha2, pergunta):
    return f'''<img class="logo" src="{G.A}/logo.png" style="top:280px;width:230px">
 <div style="position:absolute;top:610px;left:0;right:0;text-align:center;font-weight:700;letter-spacing:8px;color:var(--gold);font-size:28px">{kicker}</div>
 <div class="titulo" style="position:absolute;top:680px;left:60px;right:60px;text-align:center;font-family:Osw;font-weight:700;font-size:100px;line-height:1.04"><div class="branco">{linha1}</div><div class="metal">{linha2}</div></div>
 <div style="position:absolute;top:950px;left:120px;right:180px;text-align:center;font-size:40px;line-height:1.35;color:#e9edf5">{pergunta}<br><b style="color:#D9B579">Comenta aqui.</b></div>
 <div style="position:absolute;top:1120px;left:0;right:0;text-align:center"><span style="display:inline-block;border:3px solid #D9B579;border-radius:22px;padding:14px 40px;background:rgba(10,22,42,.85);font-family:Osw;font-weight:700;font-size:58px;color:#D9B579">CHAME NO DIRECT</span></div>
 <div style="position:absolute;top:1275px;left:0;right:0;text-align:center;font-weight:500;color:#c4ccda;font-size:34px">@fortismatcon.oficial</div>
 <div class="rodape" style="position:absolute;top:1400px;left:0;right:0;font-size:24px">FORTÍS SOLUÇÕES MATCON</div>'''


def montar(pasta, frases, inicios, secoes, cta, saida, cta_desde):
    voz = os.path.join(pasta, 'voz.mp3')
    r = Replay(pasta, voz, frases, secoes, cta, inicios=inicios, cta_desde=cta_desde)
    r.total = dur(voz) + 3.0  # cartão final ~3 s depois da última fala (reels de ~50 s)
    return r.montar(saida)
