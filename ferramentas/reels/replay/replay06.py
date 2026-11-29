"""REPLAY DA LOJA #6 (03/12/2026, 18:30) — O agrado no balcão que vira prejuízo.
Personagem real (Sâny). Fluxo ElevenLabs "Replay da Loja · 03/12 · O agrado que vira prejuízo (personagem real)".
Conta (EXEMPLO ILUSTRATIVO): agrado de R$ 6 x 15 vendas/dia x 26 dias = R$ 2.340/mês;
com margem de 30%, recuperar exige vender R$ 7.800 a mais.
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from replayreal import tag, hud_dinheiro, selo_exemplo, pausa_html, congelar, zoom_crop, cta_html, montar

R = os.path.join(AQUI, 'r06')
V = lambda n: os.path.join(R, f'{n}.mp4')
FRASES = [
    'ESSA LOJA DÁ **R$ 2.340** DE PRESENTE POR MÊS. VOCÊ VIU ONDE?',
    'VENDA FECHADA NO **BALCÃO**.',
    'E O VENDEDOR COLOCA NA SACOLA UM **PACOTINHO DE PARAFUSO**. DE AGRADO.',
    'COMENTA ONDE FOI O ERRO **ANTES DO REPLAY**.',
    'REPLAY. UM AGRADO DE **R$ 6**.',
    'PARECE NADA. MAS ELE FAZ ISSO EM **15 VENDAS POR DIA**.',
    'EM 26 DIAS, SÃO **R$ 2.340** SAINDO DE GRAÇA.',
    'COM MARGEM DE 30%, PRA RECUPERAR ISSO,',
    'A LOJA PRECISA VENDER **R$ 7.800 A MAIS**.',
    'SÓ PRA **EMPATAR**.',
    'AGORA, O **JEITO CERTO**.',
    'AGRADO **TEM REGRA**: QUEM PODE DAR, QUANTO E PRA QUEM.',
    'CLIENTE FIEL GANHA **BENEFÍCIO COMBINADO**, NÃO BRINDE NO IMPROVISO.',
    'NA SUA LOJA, QUEM DECIDE O AGRADO?',
    'COMENTA AQUI E CHAMA A FORTÍS NO DIRECT.',
]
INICIOS = [0.0, 6.24, 8.12, 13.04, 15.92, 18.80, 23.36, 28.80, 31.88, 36.04, 37.44, 39.44, 44.12, 48.84, 51.28]
RED, GOLD, GREEN = '#e0484f', '#D9B579', '#3fb37f'

if __name__ == '__main__':
    pausa = congelar(V('A'), os.path.join(R, 'A-pausa.mp4'), 2.9)
    SECOES = [
        {'clipe': V('A'), 'frases': [0, 1, 2], 'tags': {2: [tag('✕ AGRADO SEM REGRA', 'ruim')]}},
        {'clipe': pausa, 'frases': [3], 'tags': {3: [pausa_html()]}},
        {'clipe': V('A'), 'frases': [4, 5], 'replay': True, 'crop': zoom_crop(V('A')),
         'hud': hud_dinheiro('AGRADO NO BALCÃO', [('POR VENDA', 'R$ 6', 20, RED), ('POR DIA (15 VENDAS)', 'R$ 90', 60, RED)])},
        {'clipe': V('B-limpo'), 'frases': [6, 7], 'replay': True,
         'hud': hud_dinheiro('NO MÊS (26 DIAS)', [('SAINDO DE GRAÇA', 'R$ 2.340', 100, RED)])},
        {'clipe': V('C'), 'frases': [8, 9],
         'tags': {8: [selo_exemplo(), tag('R$ 2.340 ÷ 30% = R$ 7.800', 'ruim')],
                  9: [selo_exemplo(), tag('VENDER MAIS SÓ PRA EMPATAR', 'ruim')]}},
        {'clipe': V('D-limpo'), 'frases': [10, 11, 12],
         'tags': {11: [tag('✓ AGRADO COM REGRA', 'ok')], 12: [tag('✓ BENEFÍCIO COMBINADO', 'ok')]}},
    ]
    CTA = cta_html('REPLAY DA LOJA', 'QUEM DECIDE', 'O AGRADO?', 'Na sua loja, agrado tem regra?')
    saida = os.path.join(AQUI, '..', '..', '..', 'posts', '2026-12', 'reels', 'replay06-agrado-no-balcao-voz-sany.mp4')
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    print('duração', montar(R, FRASES, INICIOS, SECOES, CTA, saida, cta_desde=13))
