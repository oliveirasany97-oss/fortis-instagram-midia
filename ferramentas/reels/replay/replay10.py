"""REPLAY DA LOJA 3D #10 — Compra: desconto bom em item que não gira.
Fluxo ElevenLabs "Replay da Loja 3D · Compra (preço x giro)" (SM6j3mcSPvaFYn6eMGDI).
Conta (EXEMPLO ILUSTRATIVO): 200 caixas a R$ 50 (já com 15% de desconto) = R$ 10.000; venda de 10 caixas/mês
-> 20 meses de estoque; volta ao caixa R$ 500/mês (a custo).
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from replay3d import (tag, hud_dinheiro, selo_exemplo, pausa_html, congelar, zoom_crop, cta_html, montar,
                      ida_e_volta, borrar, acelerar_voz, inicios, RED, GOLD)

R = os.path.join(AQUI, 'r10')
P = lambda n: os.path.join(R, n)
T = 1.05
FRASES = [
    'ELE GANHOU **15% DE DESCONTO**.',
    'E PRENDEU **R$ 10 MIL** NA PRATELEIRA.',
    'O REPRESENTANTE OFERECEU UMA **CONDIÇÃO IMPERDÍVEL**.',
    'ELE COMPROU **200 CAIXAS** DE UM ITEM SÓ.',
    'COMENTA O ERRO, **ANTES DO REPLAY**.',
    'REPLAY. ESSE ITEM VENDE **10 CAIXAS POR MÊS**.',
    '200 CAIXAS SÃO **20 MESES DE ESTOQUE**.',
    'SÃO **R$ 10 MIL PARADOS**.',
    'E VOLTAM SÓ **R$ 500 POR MÊS** PRO CAIXA.',
    'ENQUANTO ISSO, FALTA DINHEIRO PRO **ITEM QUE GIRA**.',
    'AGORA, O **JEITO CERTO**.',
    'COMPRADOR BOM NÃO COMPRA PREÇO. **COMPRA GIRO**.',
    'VENDA MÉDIA + **PRAZO DE ENTREGA** + **MARGEM DE SEGURANÇA**.',
    'DESCONTO SÓ VALE SE O ESTOQUE **GIRAR ANTES DO BOLETO VENCER**.',
    'NA SUA LOJA, QUEM DECIDE A COMPRA: **O PREÇO OU O GIRO**?',
    'COMENTA E CHAMA A FORTÍS NO DIRECT.',
]
INICIOS = inicios([0.0, 2.96, 5.84, 9.44, 12.8, 15.04, 19.04, 22.32, 24.64, 27.76, 31.04, 33.12,
                   37.04, 41.76, 46.0, 50.08], tempo=T)

if __name__ == '__main__':
    acelerar_voz(P('voz-orig.mp3'), P('voz.mp3'), tempo=T)
    # A: letras inventadas pela IA nos rótulos das latas de tinta
    a_limpo = borrar(P('A.mp4'), P('A-limpo.mp4'), [(140, 860, 380, 240)])
    a_pp = ida_e_volta(a_limpo, P('A-vaivem.mp4'))
    pausa = congelar(a_limpo, P('A-pausa.mp4'), 2.4)
    # B: marca inventada pela IA na lateral da empilhadeira
    b_pp = ida_e_volta(borrar(P('B.mp4'), P('B-limpo.mp4'), [(0, 1380, 480, 420)]), P('B-vaivem.mp4'))
    c_pp = ida_e_volta(P('C.mp4'), P('C-vaivem.mp4'))
    d_pp = ida_e_volta(P('D.mp4'), P('D-vaivem.mp4'))
    SECOES = [
        {'clipe': a_pp, 'frases': [0, 1, 2, 3], 'tags': {3: [tag('✕ 200 CAIXAS DE UMA VEZ', 'ruim')]}},
        {'clipe': pausa, 'frases': [4], 'tags': {4: [pausa_html()]}},
        {'clipe': b_pp, 'frases': [5, 6, 7], 'replay': True,
         'hud': hud_dinheiro('ESTOQUE x VENDA', [('VENDA POR MÊS', '10 CX', 5, GOLD),
                                                ('ESTOQUE COMPRADO', '200 CX · 20 MESES', 100, RED)]),
         'tags': {5: [selo_exemplo(560)], 6: [selo_exemplo(560)],
                  7: [selo_exemplo(560), tag('✕ R$ 10 MIL PARADOS', 'ruim')]}},
        {'clipe': c_pp, 'frases': [8, 9], 'replay': True,
         'hud': hud_dinheiro('CAIXA DA LOJA', [('SAIU NA COMPRA', 'R$ 10.000', 100, RED),
                                              ('VOLTA POR MÊS', 'R$ 500', 5, GOLD)]),
         'tags': {8: [selo_exemplo(560)], 9: [selo_exemplo(560), tag('✕ FALTA O ITEM QUE GIRA', 'ruim')]}},
        {'clipe': d_pp, 'frases': [10, 11, 12],
         'tags': {11: [tag('✓ COMPRA PELO GIRO', 'ok')], 12: [tag('✓ VENDA + PRAZO + SEGURANÇA', 'ok')]}},
        {'clipe': a_pp, 'frases': [13, 14], 'crop': zoom_crop(P('A.mp4'), 0.8, 0.0),
         'tags': {13: [tag('✓ GIRA ANTES DO BOLETO', 'ok')]}},
    ]
    CTA = cta_html('COMPRA', 'PREÇO', 'OU GIRO?', 'Na sua loja, quem decide a compra?')
    saida = os.path.join(AQUI, '..', '..', '..', 'posts', '2026-12', 'reels', 'replay10-preco-ou-giro-3d-voz-sany.mp4')
    print('duração', montar(R, FRASES, INICIOS, SECOES, CTA, saida, cta_desde=15))
