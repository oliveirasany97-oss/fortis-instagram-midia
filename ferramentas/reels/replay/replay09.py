"""REPLAY DA LOJA 3D #9 — Precificação: markup não é margem.
Fluxo ElevenLabs "Replay da Loja 3D · Precificação (markup x margem)" (LKT2bAJ6abeL90LWu7x7).
Conta (EXEMPLO ILUSTRATIVO, margem bruta antes de impostos e despesas):
custo R$ 100 + 30% = R$ 130 -> lucro R$ 30 = 23,1% da venda; 10% de desconto -> R$ 117, lucro R$ 17 (-43,3%);
preço para 30% de margem = 100 / 0,70 = R$ 142,86 (lucro 42,86 = 30,0%).
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from replay3d import (tag, hud_dinheiro, selo_exemplo, pausa_html, congelar, zoom_crop, cta_html, montar,
                      ida_e_volta, borrar, acelerar_voz, inicios, RED, GOLD, GREEN)

R = os.path.join(AQUI, 'r09')
P = lambda n: os.path.join(R, n)
FRASES = [
    'ESSA LOJA ACHA QUE GANHA **30%**.',
    'GANHA **23%**.',
    'O PRODUTO CUSTOU **R$ 100**.',
    'ELE SOMOU 30%: **R$ 130** NA ETIQUETA.',
    'COMENTA O ERRO, **ANTES DO REPLAY**.',
    'REPLAY. 30% EM CIMA DO CUSTO É **MARKUP**. NÃO É **MARGEM**.',
    'DOS R$ 130, FICAM **R$ 30**.',
    'SÃO **23%** DA VENDA.',
    'AÍ O VENDEDOR DÁ **10% DE DESCONTO**.',
    'SOBRAM **R$ 17**.',
    'O LUCRO CAIU **43%**.',
    'AGORA, O **JEITO CERTO**.',
    'QUER **30% DE MARGEM**?',
    'DIVIDE O CUSTO POR **0,7**.',
    'DÁ **R$ 142,86**.',
    'E DESCONTO, SÓ NO **LIMITE QUE A LIDERANÇA DEFINIU**.',
    'NA SUA LOJA, O PREÇO É POR **MARKUP OU POR MARGEM**?',
    'COMENTA E CHAMA A FORTÍS NO DIRECT.',
]
INICIOS = inicios([0.0, 3.16, 4.8, 7.04, 10.88, 12.96, 18.16, 20.56, 22.72, 25.64, 27.8, 30.72,
                   32.72, 34.6, 37.32, 39.96, 43.52, 47.12], tempo=1.0)
NOTA = 'Exemplo ilustrativo · margem bruta, antes de impostos e despesas'

if __name__ == '__main__':
    acelerar_voz(P('voz-orig.mp3'), P('voz.mp3'), tempo=1.0)
    a_pp = ida_e_volta(P('A.mp4'), P('A-vaivem.mp4'))
    pausa = congelar(P('A.mp4'), P('A-pausa.mp4'), 2.6)
    # B: caixas e placa com letras inventadas pela IA no fundo
    b_limpo = borrar(P('B.mp4'), P('B-limpo.mp4'), [(800, 280, 280, 560), (0, 800, 140, 170)])
    b_pp = ida_e_volta(b_limpo, P('B-vaivem.mp4'))
    c_pp = ida_e_volta(P('C.mp4'), P('C-vaivem.mp4'))
    d_pp = ida_e_volta(P('D.mp4'), P('D-vaivem.mp4'))
    SECOES = [
        {'clipe': a_pp, 'frases': [0, 1, 2, 3],
         'tags': {2: [selo_exemplo(), tag('CUSTO R$ 100')], 3: [selo_exemplo(), tag('✕ CUSTO + 30% = R$ 130', 'ruim')]}},
        {'clipe': pausa, 'frases': [4], 'tags': {4: [pausa_html()]}},
        {'clipe': a_pp, 'frases': [5, 6, 7], 'replay': True, 'crop': zoom_crop(P('A.mp4')), 'fonte': NOTA,
         'hud': hud_dinheiro('O QUE ELE ACHA x O QUE É', [('MARKUP SOBRE O CUSTO', '30%', 60, GOLD),
                                                          ('MARGEM SOBRE A VENDA', '23%', 46, RED)]),
         'tags': {5: [tag('✕ MARKUP ≠ MARGEM', 'ruim')], 7: [tag('R$ 30 ÷ R$ 130 = 23%', 'ruim')]}},
        {'clipe': b_pp, 'frases': [8, 9, 10], 'replay': True, 'fonte': NOTA,
         'hud': hud_dinheiro('LUCRO DA VENDA', [('SEM DESCONTO · R$ 130', 'R$ 30', 60, GOLD),
                                               ('COM 10% · R$ 117', 'R$ 17', 34, RED)]),
         'tags': {10: [tag('✕ LUCRO −43%', 'ruim')]}},
        {'clipe': c_pp, 'frases': [11, 12, 13, 14], 'fonte': NOTA,
         'tags': {13: [tag('✓ PREÇO = CUSTO ÷ 0,7', 'ok')], 14: [tag('✓ R$ 142,86 = 30% DE MARGEM', 'ok')]}},
        {'clipe': d_pp, 'frases': [15, 16], 'tags': {15: [tag('✓ DESCONTO COM LIMITE', 'ok')]}},
    ]
    CTA = cta_html('PRECIFICAÇÃO', 'MARKUP NÃO', 'É MARGEM', 'Na sua loja, o preço é por markup ou por margem?')
    saida = os.path.join(AQUI, '..', '..', '..', 'posts', '2026-12', 'reels', 'replay09-markup-nao-e-margem-3d-voz-sany.mp4')
    print('duração', montar(R, FRASES, INICIOS, SECOES, CTA, saida, cta_desde=17))
