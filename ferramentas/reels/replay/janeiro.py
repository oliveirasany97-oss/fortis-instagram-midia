"""Experimento de janeiro/2027: padrão único dos reels Replay (E7, E5, E3, E1).
Todos: 18:30, 25 a 35 s, voz clonada do Sâny, mesma capa e mesmo cartão final. Nada muda entre eles além de
conteúdo, abertura e tema.

    python3 replay12.py --rascunho   # monta com clipes e voz PROVISÓRIOS, só para conferir texto, tempo e layout
    python3 replay12.py              # exige A/B/C.mp4, voz-orig.mp3 e INICIOS_VOZ preenchido
"""
import os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from replay3d import *  # noqa: F401,F403
from replay3d import sh, montar, acelerar_voz
PAL_S = 2.55  # palavras por segundo, estimativa para o rascunho

def estimar(falas):
    t, ini = 0.0, []
    for f in falas:
        ini.append(round(t, 2)); t += len(re.findall(r'\w+', f)) / PAL_S + 0.25
    return ini, t

def produzir(pasta, falas, frases, inicios_voz, secoes_fn, cta, saida, clipes='ABC'):
    assert len(falas) == len(frases), 'cada fala precisa de uma legenda'
    rasc = '--rascunho' in sys.argv
    if rasc: pasta = pasta + '-rascunho'  # material provisório nunca se mistura com o definitivo
    P = lambda n: os.path.join(pasta, n)
    os.makedirs(pasta, exist_ok=True)
    if rasc:
        ini, total = estimar(falas)
        for c, cor in zip(clipes, ('0x31507d', '0x6b4a3a', '0x2f6650', '0x555555')):
            sh(f"ffmpeg -y -f lavfi -i color={cor}:s=1080x1920:r=30:d=5 -pix_fmt yuv420p '{P(c + '.mp4')}'")
        sh(f"ffmpeg -y -f lavfi -i sine=f=180:d={total:.2f} -af volume=0.05 '{P('voz.mp3')}'")
        saida = P('RASCUNHO.mp4')
    else:
        faltam = [n for n in [c + '.mp4' for c in clipes] + ['voz-orig.mp3'] if not os.path.exists(P(n))]
        if faltam or not inicios_voz:
            raise SystemExit(f'Falta produzir: {faltam or "INICIOS_VOZ (transcrição palavra a palavra)"}')
        ini = inicios_voz; acelerar_voz(P('voz-orig.mp3'), P('voz.mp3'), tempo=1.0)
    d = montar(pasta, frases, ini, secoes_fn(P), cta, saida, cta_desde=len(frases) - 1)
    print('duração', round(d, 1), 's', saida)
    if not 25 <= d <= 35.5: print('ATENÇÃO: fora do padrão de 25 a 35 s')
