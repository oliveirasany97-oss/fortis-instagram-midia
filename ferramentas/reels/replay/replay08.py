"""REPLAY DA LOJA 3D #8 — Reforma tributária: o cliente construtora e o crédito da nota.
Fluxo ElevenLabs "Replay da Loja 3D · Reforma tributária (Simples x crédito)" (jTkdyMPjn4yHYcWkbRV3).
Fontes (2 por dado):
- CBS vale em 2027 no lugar de PIS/Cofins: Agência Senado (16/12/2024) e CNN Brasil / InvestNews.
- Simples pode recolher IBS/CBS pelo regime regular (LC 214/2025, art. 41 §3º), opção semestral; com tudo no DAS o
  crédito do comprador fica limitado ao valor pago no Simples (art. 47 §9º): Contábeis, Jornal Contábil, Fenacon, Migalhas.
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from replay3d import (tag, hud_dinheiro, selo_exemplo, pausa_html, congelar, zoom_crop, cta_html, montar,
                      ida_e_volta, borrar, acelerar_voz, inicios, RED, GREEN)

R = os.path.join(AQUI, 'r08')
P = lambda n: os.path.join(R, n)
FRASES = [
    'EM 2027, ESSA LOJA PODE PERDER O **CLIENTE CONSTRUTORA**.',
    'E O PREÇO **NEM MUDOU**.',
    'O COMPRADOR DA CONSTRUTORA **COMPAROU DOIS ORÇAMENTOS**.',
    '**MESMO PREÇO**. E FECHOU COM **A OUTRA LOJA**.',
    'COMENTA POR QUE ELE TROCOU, **ANTES DO REPLAY**.',
    'REPLAY. EM 2027, A **CBS** PASSA A VALER DE VERDADE,',
    'NO LUGAR DO **PIS E DA COFINS**.',
    'E O IMPOSTO NOVO FUNCIONA **POR CRÉDITO**.',
    'EMPRESA DO REGIME REGULAR **DESCONTA O IMPOSTO** DA NOTA QUE COMPRA.',
    'SE SUA LOJA É DO **SIMPLES** E DEIXA TUDO **DENTRO DO DAS**,',
    'O CRÉDITO QUE SUA NOTA ENTREGA **É MENOR**.',
    'PRA CONSTRUTORA, O MESMO PREÇO **SAI MAIS CARO**.',
    'AGORA, O **JEITO CERTO**.',
    'SEPARA HOJE **QUANTO VOCÊ VENDE PRA EMPRESA**.',
    'COM SEU CONTADOR, SIMULA **IBS E CBS FORA DO DAS**.',
    'NÃO É VANTAGEM PRA TODO MUNDO. **É CONTA, NÃO CHUTE**.',
    'QUANTO DA SUA VENDA HOJE **É PRA EMPRESA**?',
    'COMENTA AQUI E CHAMA A FORTÍS NO DIRECT.',
]
INICIOS = inicios([0.0, 4.64, 6.56, 10.0, 13.12, 16.24, 21.4, 23.84, 26.72, 31.28, 34.88, 37.92,
                   41.44, 43.76, 46.72, 51.92, 55.92, 58.48])
FONTE = 'Fontes: LC 214/2025 (arts. 41 e 47) · Agência Senado'

if __name__ == '__main__':
    acelerar_voz(P('voz-orig.mp3'), P('voz.mp3'))
    pausa = congelar(P('A.mp4'), P('A-pausa.mp4'), 3.0)
    a_rep = ida_e_volta(P('A.mp4'), P('A-vaivem.mp4'))
    b_pp = ida_e_volta(P('B.mp4'), P('B-vaivem.mp4'))
    # C: rótulos das latas e cartaz da parede com letras inventadas pela IA
    c_limpo = borrar(P('C.mp4'), P('C-limpo.mp4'), [(500, 100, 580, 330), (0, 160, 300, 380)])
    c_pp = ida_e_volta(c_limpo, P('C-vaivem.mp4'))
    # D: a partir de ~2,5 s aparece letra inventada na empilhadeira -> só o aperto de mão, ida e volta
    d_pp = ida_e_volta(P('D.mp4'), P('D-vaivem.mp4'), 0.0, 2.4)
    SECOES = [
        {'clipe': P('A.mp4'), 'frases': [0, 1]},
        {'clipe': P('A.mp4'), 'frases': [2, 3], 'crop': zoom_crop(P('A.mp4'), 0.8, 0.0),
         'tags': {3: [tag('✕ CLIENTE FOI PRA OUTRA LOJA', 'ruim')]}},
        {'clipe': pausa, 'frases': [4], 'tags': {4: [pausa_html()]}},
        {'clipe': b_pp, 'frases': [5, 6, 7, 8], 'replay': True, 'fonte': FONTE,
         'tags': {7: [tag('IMPOSTO POR CRÉDITO')], 8: [tag('✓ CRÉDITO CHEIO NA NOTA', 'ok')]}},
        {'clipe': a_rep, 'frases': [9, 10, 11], 'replay': True, 'crop': zoom_crop(P('A.mp4')), 'fonte': FONTE,
         'hud': hud_dinheiro('CRÉDITO QUE A NOTA ENTREGA', [('SUA LOJA · SIMPLES NO DAS', 'MENOR', 28, RED),
                                                           ('OUTRA LOJA · REGIME REGULAR', 'CHEIO', 92, GREEN)]),
         'tags': {9: [selo_exemplo(560)], 10: [selo_exemplo(560), tag('✕ CRÉDITO MENOR', 'ruim')],
                  11: [selo_exemplo(560), tag('✕ MESMO PREÇO, CUSTO MAIOR', 'ruim')]}},
        {'clipe': c_pp, 'frases': [12, 13, 14],
         'tags': {13: [tag('✓ % DA VENDA PRA EMPRESA', 'ok')], 14: [tag('✓ SIMULAÇÃO COM O CONTADOR', 'ok')]}},
        {'clipe': d_pp, 'frases': [15, 16], 'tags': {15: [tag('✓ DECISÃO PELA CONTA', 'ok')]}},
    ]
    CTA = cta_html('REFORMA TRIBUTÁRIA', 'SUA NOTA', 'DÁ CRÉDITO?', 'Quanto da sua venda hoje é pra empresa?')
    saida = os.path.join(AQUI, '..', '..', '..', 'posts', '2026-12', 'reels', 'replay08-reforma-credito-da-nota-3d-voz-sany.mp4')
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    print('duração', montar(R, FRASES, INICIOS, SECOES, CTA, saida, cta_desde=17))
