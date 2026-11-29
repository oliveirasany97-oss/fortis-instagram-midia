"""REPLAY DA LOJA #3 (29/11/2026, 18:30) — O vendedor no WhatsApp e o cliente que foi embora.
Personagem real (Sâny). Fluxo ElevenLabs "Replay da Loja · 29/11 · WhatsApp no balcão (personagem real)".
Clipes em r03/A.mp4 (erro), B.mp4 (cliente sai), C.mp4 (Sâny), D.mp4 (jeito certo); voz em r03/voz.mp3.
Conta (EXEMPLO ILUSTRATIVO): lista de R$ 480 x margem de 30% = R$ 144 de lucro perdido.
"""
import os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from replayreal import tag, hud_dinheiro, selo_exemplo, pausa_html, congelar, zoom_crop, cta_html, montar

R = os.path.join(AQUI, 'r03')
V = lambda n: os.path.join(R, f'{n}.mp4')

FRASES = [
    'ESSA LOJA ACABOU DE PERDER **R$ 480**. VOCÊ VIU ONDE?',
    'O CLIENTE CHEGOU COM A **LISTA NA MÃO**.',
    'E O VENDEDOR FICOU NO **WHATSAPP**.',
    'COMENTA ONDE FOI O ERRO **ANTES DO REPLAY**.',
    'REPLAY. REPARA: **4 MINUTOS** DE ESPERA.',
    'NINGUÉM DISSE UM **BOM DIA**.',
    'O CLIENTE FOI EMBORA E COMPROU **NO VIZINHO**.',
    'ERA UMA LISTA DE **R$ 480**.',
    'COM MARGEM DE 30%, SÃO **R$ 144 DE LUCRO** QUE SAÍRAM PELA PORTA.',
    'E ESSE CLIENTE **NÃO VOLTA** SOZINHO.',
    'AGORA, O **JEITO CERTO**.',
    'QUEM CHEGA NO BALCÃO **VEM PRIMEIRO**.',
    'WHATSAPP TEM **HORA E RESPONSÁVEL**.',
    'NA SUA LOJA, QUEM ATENDE O WHATSAPP?',
    'COMENTA AQUI E CHAMA A FORTÍS NO DIRECT.',
]
# inícios pela transcrição palavra a palavra (ElevenLabs Scribe), 0,08 s antes da 1ª palavra
INICIOS = [0.0, 5.44, 7.84, 9.92, 12.80, 16.72, 18.56, 21.28, 24.48, 30.40, 33.28, 35.28, 37.84, 40.64, 43.12]

RED, GOLD, GREEN = '#e0484f', '#D9B579', '#3fb37f'

if __name__ == '__main__':
    pausa = congelar(V('A'), os.path.join(R, 'A-pausa.mp4'), 3.2)
    SECOES = [
        {'clipe': V('A'), 'frases': [0, 1, 2],
         'tags': {2: [tag('✕ VENDEDOR NO CELULAR', 'ruim')]}},
        {'clipe': pausa, 'frases': [3], 'tags': {3: [pausa_html()]}},
        {'clipe': V('A'), 'frases': [4, 5], 'replay': True, 'crop': zoom_crop(V('A')),
         'hud': hud_dinheiro('CLIENTE ESPERANDO', [('ESPERA NO BALCÃO', '4 MIN', 85, RED), ('ATENDIMENTO', 'NENHUM', 4, RED)]),
         'tags': {5: [tag('✕ SEM BOM DIA', 'ruim')]}},
        {'clipe': V('B'), 'frases': [6, 7], 'replay': True, 'crop': (750, 1334, 330, 230),  # tira os sacos com letras geradas pela IA
         'hud': hud_dinheiro('VENDA DA LOJA', [('LISTA DO CLIENTE', 'R$ 480', 100, GOLD), ('VENDIDO', 'R$ 0', 2, RED)]),
         'tags': {6: [tag('✕ COMPROU NO VIZINHO', 'ruim')]}},
        {'clipe': V('C'), 'frases': [8, 9],
         'tags': {8: [selo_exemplo(), tag('R$ 480 × 30% = R$ 144 PERDIDOS', 'ruim')],
                  9: [selo_exemplo(), tag('✕ CLIENTE PERDIDO', 'ruim')]}},
        {'clipe': V('D-limpo'), 'frases': [10, 11, 12],  # D-limpo: logo inventado na camisa desfocado (delogo)
         'tags': {11: [tag('✓ CLIENTE DO BALCÃO PRIMEIRO', 'ok')], 12: [tag('✓ WHATSAPP COM HORA E DONO', 'ok')]}},
    ]
    CTA = cta_html('REPLAY DA LOJA', 'QUEM ATENDE', 'O WHATSAPP?', 'Na sua loja, quem cuida do WhatsApp?')
    saida = os.path.join(AQUI, '..', '..', '..', 'posts', '2026-11', 'reels', 'replay03-whatsapp-no-balcao-voz-sany.mp4')
    print('duração', montar(R, FRASES, INICIOS, SECOES, CTA, saida, cta_desde=13))
