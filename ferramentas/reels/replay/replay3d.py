"""REPLAY DA LOJA 3D — temas estratégicos (29/11/2026).

Volta ao visual 3D do replay01 (pilha de cimento) com o formato de ~50 s:
gancho com número, erro, PAUSA "comenta antes do replay", REPLAY com HUD, conta (EXEMPLO ILUSTRATIVO),
jeito certo, pergunta + direct. Reaproveita o kit do replayreal (tags, HUD, selo, pausa, CTA).

Extras deste módulo:
- ida_e_volta(): clipe + clipe ao contrário (10 s de movimento sem câmera lenta travada).
- borrar(): desfoque forte em caixas onde a IA inventou letras (rótulos, cartazes).
- acelerar_voz(): narração 12% mais rápida (o eleven_v4 fala pausado) e inícios das frases recalculados.
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from replayreal import tag, hud_dinheiro, selo_exemplo, pausa_html, congelar, zoom_crop, cta_html, montar  # noqa: F401
from replaykit import sh, dur  # noqa: F401

RED, GOLD, GREEN = '#e0484f', '#D9B579', '#3fb37f'
TEMPO = 1.12


def ida_e_volta(clipe, saida, t0=0.0, t1=None):
    """Trecho [t0,t1] do clipe seguido dele mesmo ao contrário."""
    t1 = t1 or dur(clipe)
    sh(f"ffmpeg -y -ss {t0} -to {t1} -i '{clipe}' -filter_complex \"[0:v]fps=30,split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1[v]\" "
       f"-map [v] -an -c:v libx264 -crf 16 '{saida}'")
    return saida


def borrar(clipe, saida, caixas):
    """caixas: [(x, y, w, h)] em pixels do clipe 1080x1920 — desfoque forte só dentro delas."""
    flt, ult = ['[0:v]split=%d[base]%s' % (len(caixas) + 1, ''.join(f'[c{i}]' for i in range(len(caixas))))], 'base'
    for i, (x, y, w, h) in enumerate(caixas):
        flt.append(f'[c{i}]crop={w}:{h}:{x}:{y},gblur=sigma=28[b{i}]')
        flt.append(f'[{ult}][b{i}]overlay={x}:{y}[o{i}]')
        ult = f'o{i}'
    sh(f"ffmpeg -y -i '{clipe}' -filter_complex \"{';'.join(flt)}\" -map [{ult}] -an -c:v libx264 -crf 16 '{saida}'")
    return saida


def acelerar_voz(orig, saida, tempo=TEMPO):
    sh(f"ffmpeg -y -i '{orig}' -af atempo={tempo} -b:a 192k '{saida}'")
    return saida


def inicios(tempos_orig, tempo=TEMPO):
    """Inícios das frases (da transcrição palavra a palavra, 0,08 s antes da 1ª palavra) na voz acelerada."""
    return [0.0 if t == 0 else round(max(0.0, t - 0.08) / tempo, 3) for t in tempos_orig]
