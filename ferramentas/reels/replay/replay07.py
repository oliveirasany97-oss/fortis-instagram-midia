"""REPLAY DA LOJA #7 (04/12/2026, 18:30) — O arredondamento no caixa.
Personagem real (Sâny). Fluxo ElevenLabs "Replay da Loja · 04/12 · Arredondamento no caixa (personagem real)".
Conta (EXEMPLO ILUSTRATIVO): R$ 154,90 cobrado como R$ 150 = R$ 4,90; 40 vendas/dia x 26 dias = R$ 5.096/mês.
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from replayreal import tag, hud_dinheiro, selo_exemplo, pausa_html, congelar, zoom_crop, cta_html, montar

R = os.path.join(AQUI, 'r07')
V = lambda n: os.path.join(R, f'{n}.mp4')
FRASES = [
    'ESSA LOJA PERDE **R$ 5 MIL** POR MÊS NO CAIXA. VOCÊ VIU ONDE?',
    'A COMPRA DEU **R$ 154,90**.',
    'E O CAIXA: FAZ **R$ 150**, QUE TÁ BOM.',
    'COMENTA ONDE FOI O ERRO **ANTES DO REPLAY**.',
    'REPLAY. **R$ 4,90** DE ARREDONDAMENTO.',
    'PARECE **POUCO**.',
    'MAS SÃO **40 VENDAS POR DIA**, EM 26 DIAS.',
    '**R$ 5.096** POR MÊS.',
    'É DINHEIRO DA LOJA **SAINDO PELA GAVETA**.',
    'E NINGUÉM **REGISTROU** NADA.',
    'AGORA, O **JEITO CERTO**.',
    'DESCONTO **SÓ COM REGRA** E REGISTRADO NO SISTEMA.',
    'O CAIXA COBRA **O VALOR CERTO**, COM SIMPATIA.',
    'NA SUA LOJA, O CAIXA ARREDONDA?',
    'COMENTA AQUI E CHAMA A FORTÍS NO DIRECT.',
]
INICIOS = [0.0, 5.12, 8.00, 10.80, 13.52, 16.72, 18.00, 22.08, 25.20, 27.68, 29.84, 31.76, 35.50, 38.68, 40.88]
RED, GOLD, GREEN = '#e0484f', '#D9B579', '#3fb37f'

if __name__ == '__main__':
    pausa = congelar(V('A'), os.path.join(R, 'A-pausa.mp4'), 2.8)
    SECOES = [
        {'clipe': V('A'), 'frases': [0, 1, 2], 'tags': {2: [tag('✕ ARREDONDOU PRA BAIXO', 'ruim')]}},
        {'clipe': pausa, 'frases': [3], 'tags': {3: [pausa_html()]}},
        {'clipe': V('A'), 'frases': [4, 5], 'replay': True, 'crop': zoom_crop(V('A')),
         'hud': hud_dinheiro('NA VENDA', [('VALOR DA COMPRA', 'R$ 154,90', 100, GOLD), ('COBRADO', 'R$ 150,00', 97, RED)])},
        {'clipe': V('B'), 'frases': [6, 7], 'replay': True,
         'hud': hud_dinheiro('NO MÊS', [('40 VENDAS × 26 DIAS', 'R$ 5.096', 100, RED)])},
        {'clipe': V('C'), 'frases': [8, 9],
         'tags': {8: [selo_exemplo(), tag('R$ 4,90 × 40 × 26 = R$ 5.096', 'ruim')],
                  9: [selo_exemplo(), tag('✕ SEM REGISTRO', 'ruim')]}},
        {'clipe': V('D-limpo'), 'frases': [10, 11, 12],
         'tags': {11: [tag('✓ DESCONTO COM REGRA', 'ok')], 12: [tag('✓ VALOR CERTO, COM SIMPATIA', 'ok')]}},
    ]
    CTA = cta_html('REPLAY DA LOJA', 'O CAIXA', 'ARREDONDA?', 'Na sua loja, o caixa cobra o valor certo?')
    saida = os.path.join(AQUI, '..', '..', '..', 'posts', '2026-12', 'reels', 'replay07-arredondamento-no-caixa-voz-sany.mp4')
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    print('duração', montar(R, FRASES, INICIOS, SECOES, CTA, saida, cta_desde=13))
