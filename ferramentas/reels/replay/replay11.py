"""REPLAY DA LOJA 3D #11 — FORTÍS FLOW: a venda perdida que ninguém anota (ruptura).
Fluxo ElevenLabs "Replay da Loja 3D · Fortís Flow (venda perdida)" (DBDrU7jqYnWeUaIkqsxM).
Conta (EXEMPLO ILUSTRATIVO): 5 pedidos/dia sem o item x R$ 80 = R$ 400/dia; 26 dias = R$ 10.400/mês.
No Flow: demanda do tipo Ruptura lançada pelo vendedor -> Fila de compra -> comprador decide.
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from replay3d import (tag, hud_dinheiro, selo_exemplo, pausa_html, congelar, zoom_crop, cta_html, montar,
                      ida_e_volta, borrar, acelerar_voz, inicios, RED)

R = os.path.join(AQUI, 'r11')
P = lambda n: os.path.join(R, n)
FRASES = [
    'ESSA LOJA PERDE VENDA TODO DIA. **E NÃO SABE QUAL**.',
    'O CLIENTE **PEDIU UM ITEM**.',
    'O VENDEDOR OLHOU E DISSE: **ACABOU**.',
    'COMENTA ONDE A LOJA PERDEU, **ANTES DO REPLAY**.',
    'REPLAY. O CLIENTE FOI EMBORA E **NINGUÉM ANOTOU**.',
    'O COMPRADOR **NUNCA SOUBE QUE FALTOU**.',
    '5 PEDIDOS ASSIM POR DIA, DE **R$ 80**,',
    'SÃO **R$ 400 POR DIA**. **MAIS DE R$ 10 MIL POR MÊS**.',
    'AGORA, O **JEITO CERTO**.',
    'NO **FORTÍS FLOW**, O VENDEDOR LANÇA A **RUPTURA NO CELULAR**, NA HORA.',
    'O PEDIDO CAI NA **FILA DE COMPRA**.',
    'E O COMPRADOR COMPRA **O QUE O CLIENTE PEDE**, NÃO O QUE ELE ACHA.',
    'NA SUA LOJA, **ONDE FICA ANOTADO O QUE FALTOU**?',
    'COMENTA E CHAMA A FORTÍS NO DIRECT.',
]
INICIOS = inicios([0.0, 4.16, 5.84, 8.72, 12.0, 15.76, 18.64, 21.84, 26.96, 28.96, 33.44, 35.52, 39.44, 42.48],
                  tempo=1.0)

if __name__ == '__main__':
    acelerar_voz(P('voz-orig.mp3'), P('voz.mp3'), tempo=1.0)
    # A: crachá do peito e etiquetas dos sacos com letras inventadas pela IA
    a_limpo = borrar(P('A.mp4'), P('A-limpo.mp4'), [(740, 1000, 240, 190), (560, 110, 220, 200)])
    a_pp = ida_e_volta(a_limpo, P('A-vaivem.mp4'))
    pausa = congelar(a_limpo, P('A-pausa.mp4'), 3.3)
    c_pp = ida_e_volta(P('C.mp4'), P('C-vaivem.mp4'))
    d_pp = ida_e_volta(P('D.mp4'), P('D-vaivem.mp4'))
    SECOES = [
        {'clipe': a_pp, 'frases': [0, 1, 2], 'tags': {2: [tag('✕ “ACABOU” E PRONTO', 'ruim')]}},
        {'clipe': pausa, 'frases': [3], 'tags': {3: [pausa_html()]}},
        {'clipe': P('B.mp4'), 'frases': [4, 5], 'replay': True,
         'tags': {4: [tag('✕ NINGUÉM ANOTOU', 'ruim')], 5: [tag('✕ COMPRADOR NO ESCURO', 'ruim')]}},
        {'clipe': a_pp, 'frases': [6, 7], 'replay': True, 'crop': zoom_crop(P('A.mp4')),
         'hud': hud_dinheiro('VENDA PERDIDA', [('POR DIA · 5 x R$ 80', 'R$ 400', 30, RED),
                                              ('POR MÊS · 26 DIAS', 'R$ 10.400', 100, RED)]),
         'tags': {6: [selo_exemplo(560)], 7: [selo_exemplo(560)]}},
        {'clipe': c_pp, 'frases': [8, 9, 10],
         'tags': {9: [tag('✓ RUPTURA LANÇADA NA HORA', 'ok')], 10: [tag('✓ FILA DE COMPRA', 'ok')]}},
        {'clipe': d_pp, 'frases': [11, 12], 'tags': {11: [tag('✓ COMPRA O QUE O CLIENTE PEDE', 'ok')]}},
    ]
    CTA = cta_html('FORTÍS FLOW', 'ONDE FICA', 'O QUE FALTOU?', 'Na sua loja, quem anota a venda perdida?')
    saida = os.path.join(AQUI, '..', '..', '..', 'posts', '2026-12', 'reels', 'replay11-venda-perdida-flow-3d-voz-sany.mp4')
    print('duração', montar(R, FRASES, INICIOS, SECOES, CTA, saida, cta_desde=13))
