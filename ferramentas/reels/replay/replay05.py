"""REPLAY DA LOJA #5 (02/12/2026, 18:30) — A ponta de cabo que vira prejuízo.
Personagem real (Sâny). Fluxo ElevenLabs "Replay da Loja · 02/12 · Ponta de cabo (personagem real)".
Conta (EXEMPLO ILUSTRATIVO): bobina com 41 m, pedido de 37 m -> sobram 4 m; cabo 10 mm a R$ 15/m;
4 m x R$ 15 x 20 bobinas/mês = R$ 1.200 parados por mês.
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from replayreal import tag, hud_dinheiro, selo_exemplo, pausa_html, congelar, zoom_crop, cta_html, montar

R = os.path.join(AQUI, 'r05')
V = lambda n: os.path.join(R, f'{n}.mp4')
FRASES = [
    'ESSA LOJA TEM **R$ 1.200** ENROLADOS NUM CANTO. VOCÊ VIU ONDE?',
    'O CLIENTE PEDIU **37 METROS** DE CABO.',
    'O VENDEDOR CORTOU DA **BOBINA MAIS PERTO**.',
    'COMENTA ONDE FOI O ERRO **ANTES DO REPLAY**.',
    'REPLAY. AQUELA BOBINA TINHA **41 METROS**.',
    'SOBRARAM **4 METROS** QUE NINGUÉM COMPRA.',
    'PONTA DE CABO VAI PRO FUNDO DO DEPÓSITO E **VIRA PREJUÍZO**.',
    'CABO DE 10 MM, A **R$ 15 O METRO**.',
    '4 METROS DE SOBRA EM **20 BOBINAS** POR MÊS:',
    '**R$ 1.200 PARADOS**. TODO MÊS.',
    'AGORA, O **JEITO CERTO**.',
    'ANTES DE CORTAR, MEDE AS BOBINAS E ESCOLHE A QUE **NÃO DEIXA SOBRA**.',
    'E A PONTA QUE SOBRAR VIRA **RETALHO COM PREÇO** NO BALCÃO.',
    'NA SUA LOJA, ONDE ESTÃO AS PONTAS DE CABO?',
    'COMENTA AQUI E CHAMA A FORTÍS NO DIRECT.',
]
INICIOS = [0.0, 5.12, 8.40, 11.04, 14.00, 17.90, 20.72, 24.60, 28.12, 31.68, 35.60, 37.60, 42.80, 46.56, 49.44]
RED, GOLD, GREEN = '#e0484f', '#D9B579', '#3fb37f'

if __name__ == '__main__':
    pausa = congelar(V('A-limpo'), os.path.join(R, 'A-pausa.mp4'), 3.0)
    SECOES = [
        {'clipe': V('A-limpo'), 'frases': [0, 1, 2], 'tags': {2: [tag('✕ CORTOU SEM MEDIR', 'ruim')]}},
        {'clipe': pausa, 'frases': [3], 'tags': {3: [pausa_html()]}},
        {'clipe': V('A-limpo'), 'frases': [4, 5], 'replay': True, 'crop': zoom_crop(V('A-limpo')),
         'hud': hud_dinheiro('BOBINA ABERTA', [('TINHA', '41 M', 100, GOLD), ('SOBROU', '4 M', 10, RED)]),
         'tags': {5: [tag('✕ SOBRA DE 4 METROS', 'ruim')]}},
        {'clipe': V('B'), 'frases': [6, 7], 'replay': True, 'crop': (720, 1280, 230, 330),  # foca nas pontas de cabo
         'tags': {6: [tag('✕ PONTA ESQUECIDA', 'ruim')]}},
        {'clipe': V('C'), 'frases': [8, 9],
         'tags': {8: [selo_exemplo(), tag('4 M × R$ 15 × 20 BOBINAS', 'ruim')],
                  9: [selo_exemplo(), tag('R$ 1.200 PARADOS POR MÊS', 'ruim')]}},
        {'clipe': V('D-limpo'), 'frases': [10, 11, 12],  # D-limpo: 0-1,9 s ida e volta (x2), texto da camisa removido
         'tags': {11: [tag('✓ MEDE ANTES DE CORTAR', 'ok')], 12: [tag('✓ RETALHO COM PREÇO', 'ok')]}},
    ]
    CTA = cta_html('REPLAY DA LOJA', 'PONTA DE CABO', 'É DINHEIRO', 'Na sua loja, onde estão as pontas de cabo?')
    saida = os.path.join(AQUI, '..', '..', '..', 'posts', '2026-12', 'reels', 'replay05-ponta-de-cabo-voz-sany.mp4')
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    print('duração', montar(R, FRASES, INICIOS, SECOES, CTA, saida, cta_desde=13))
