"""REPLAY DA LOJA #4 (01/12/2026, 18:30) — O reajuste do fornecedor que ninguém repassou.
Personagem real (Sâny). Fluxo ElevenLabs "Replay da Loja · 01/12 · Reajuste não repassado (personagem real)".
Conta (EXEMPLO ILUSTRATIVO): R$ 20 mil de venda, custo 70% sobe 8% -> custo R$ 15.120; lucro R$ 6.000 -> R$ 4.880
(margem 30% -> 24,4%): R$ 1.120 a menos por mês.
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from replayreal import tag, hud_dinheiro, selo_exemplo, pausa_html, congelar, zoom_crop, cta_html, montar

R = os.path.join(AQUI, 'r04')
V = lambda n: os.path.join(R, f'{n}.mp4')
FRASES = [
    'ESSA LOJA PERDEU **R$ 1.120** ESTE MÊS. E NEM PERCEBEU.',
    'CHEGOU A **NOTA DO FORNECEDOR**.',
    'O FUNCIONÁRIO DEU ENTRADA E **GUARDOU NA GAVETA**.',
    'COMENTA ONDE FOI O ERRO **ANTES DO REPLAY**.',
    'REPLAY. O FORNECEDOR SUBIU O PREÇO **8%**.',
    'E O PREÇO DE VENDA **CONTINUOU O MESMO**.',
    'A LOJA PASSOU O MÊS VENDENDO COM **CUSTO NOVO E PREÇO VELHO**.',
    'EM **R$ 20 MIL** DE VENDA DESSE FORNECEDOR,',
    'A MARGEM CAIU DE **30% PARA 24%**.',
    'SÃO **R$ 1.120 A MENOS** DE LUCRO. TODO MÊS.',
    'AGORA, O **JEITO CERTO**.',
    'NOTA COM REAJUSTE VAI DIRETO PRA **QUEM FORMA O PREÇO**.',
    'E O PREÇO NOVO ENTRA **NO MESMO DIA**.',
    'NA SUA LOJA, QUEM CONFERE O REAJUSTE?',
    'COMENTA AQUI E CHAMA A FORTÍS NO DIRECT.',
]
# inícios pela transcrição palavra a palavra (ElevenLabs Scribe), 0,08 s antes da 1ª palavra
INICIOS = [0.0, 5.60, 7.52, 10.88, 14.00, 18.08, 20.96, 26.24, 29.20, 33.12, 37.84, 39.92, 43.36, 46.24, 48.80]
RED, GOLD, GREEN = '#e0484f', '#D9B579', '#3fb37f'

if __name__ == '__main__':
    pausa = congelar(V('A'), os.path.join(R, 'A-pausa.mp4'), 3.2)
    SECOES = [
        {'clipe': V('A'), 'frases': [0, 1, 2], 'tags': {2: [tag('✕ NOTA NA GAVETA', 'ruim')]}},
        {'clipe': pausa, 'frases': [3], 'tags': {3: [pausa_html()]}},
        {'clipe': V('A'), 'frases': [4, 5], 'replay': True, 'crop': zoom_crop(V('A')),
         'hud': hud_dinheiro('CUSTO x PREÇO', [('CUSTO DO FORNECEDOR', '+8%', 80, RED), ('PREÇO DE VENDA', 'IGUAL', 50, GOLD)]),
         'tags': {5: [tag('✕ PREÇO NÃO ATUALIZADO', 'ruim')]}},
        {'clipe': V('B-limpo'), 'frases': [6, 7], 'replay': True,  # B-limpo: texto inventado na camisa removido
         'hud': hud_dinheiro('MARGEM DA LOJA', [('ANTES', '30%', 60, GOLD), ('AGORA', '24,4%', 49, RED)])},
        {'clipe': V('C'), 'frases': [8, 9],
         'tags': {8: [selo_exemplo(), tag('MARGEM 30% → 24%', 'ruim')],
                  9: [selo_exemplo(), tag('− R$ 1.120 POR MÊS', 'ruim')]}},
        {'clipe': V('D-limpo'), 'frases': [10, 11, 12],  # D-limpo: a partir de 1,7 s, ida e volta, texto da camisa removido
         'tags': {11: [tag('✓ NOTA COM REAJUSTE NO PREÇO', 'ok')], 12: [tag('✓ PREÇO NOVO NO MESMO DIA', 'ok')]}},
    ]
    CTA = cta_html('REPLAY DA LOJA', 'QUEM CONFERE', 'O REAJUSTE?', 'Na sua loja, quem confere a nota do fornecedor?')
    saida = os.path.join(AQUI, '..', '..', '..', 'posts', '2026-12', 'reels', 'replay04-reajuste-nao-repassado-voz-sany.mp4')
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    print('duração', montar(R, FRASES, INICIOS, SECOES, CTA, saida, cta_desde=13))
