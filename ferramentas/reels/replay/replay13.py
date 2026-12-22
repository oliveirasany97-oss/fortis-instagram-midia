"""E5, 07/01/2027 18:30. Piso de lotes diferentes. Replay | Problema | Operação. Sem conta.

CLIPES (Kling 2.6 Pro, 9:16, 5 s, sem áudio). Etiquetas saem em branco; LOTE A e LOTE B entram na montagem.
Base: igual à do replay12.
A: Base + "Two workers load identical cardboard tile boxes onto a small delivery truck, each box has a blank white label. Static camera."
B: Base + "A living room floor being tiled, half of the floor is light beige and the other half is clearly darker beige, visible line in the middle. Slow camera rise."
C: Base + "A worker crouches beside stacked tile boxes, compares the blank labels of two boxes side by side, then gives a thumbs up."
"""
import os
from janeiro import *  # noqa
AQUI = os.path.dirname(os.path.abspath(__file__))
FALAS = [
 'O piso é o mesmo. O lote, não.', 'Replay. O pedido saiu com caixas de dois lotes,', 'e ninguém olhou a etiqueta.',
 'Depois de assentado, o tom muda no meio da sala.', 'O cliente volta, o caminhão volta, e a loja perde o dia resolvendo.',
 'O certo: antes de carregar,', 'confira lote e tonalidade em todas as caixas.',
 'Se não fechar a metragem, avise o cliente antes da entrega.', 'Quem confere o lote na sua loja?']
FRASES = [
 'O PISO É O MESMO. **O LOTE, NÃO**.', 'O PEDIDO SAIU COM CAIXAS DE **DOIS LOTES**,', 'E **NINGUÉM OLHOU A ETIQUETA**.',
 'DEPOIS DE ASSENTADO, **O TOM MUDA NO MEIO DA SALA**.', 'O CLIENTE VOLTA, O CAMINHÃO VOLTA, E **A LOJA PERDE O DIA**.',
 'O CERTO: **ANTES DE CARREGAR**,', 'CONFIRA **LOTE E TONALIDADE** EM TODAS AS CAIXAS.',
 'SE NÃO FECHAR A METRAGEM, **AVISE ANTES DA ENTREGA**.', 'QUEM CONFERE O LOTE NA SUA LOJA?']
INICIOS_VOZ = []
def secoes(P):
    return [
     {'clipe': P('A.mp4'), 'frases': [0]},
     {'clipe': P('A.mp4'), 'frases': [1, 2], 'replay': True, 'crop': zoom_crop(P('A.mp4')),
      'tags': {1: [tag('LOTE A + LOTE B')], 2: [tag('✕ ETIQUETA NÃO CONFERIDA', 'ruim')]}},
     {'clipe': P('B.mp4'), 'frases': [3, 4], 'replay': True,
      'tags': {3: [tag('✕ DOIS TONS NA MESMA SALA', 'ruim')], 4: [tag('✕ ENTREGA REFEITA', 'ruim')]}},
     {'clipe': P('C.mp4'), 'frases': [5, 6, 7],
      'tags': {6: [tag('✓ MESMO LOTE, MESMO TOM', 'ok')], 7: [tag('✓ CLIENTE AVISADO ANTES', 'ok')]}}]
CTA = cta_html('REPLAY DA LOJA', 'CONFERIU', 'O LOTE?', 'Quem confere o lote na sua loja?')
LEGENDA = """Entrega de piso na loja de material de construção: confira lote e tonalidade antes de carregar.

Se a metragem não fechar no mesmo lote, avise o cliente antes da entrega, não depois do assentamento.

Quem confere o lote na sua loja?

#materialdeconstrucao #lojadematerialdeconstrucao #varejomatcon #logistica #pisos"""
if __name__ == '__main__':
    produzir(os.path.join(AQUI, 'r13'), FALAS, FRASES, INICIOS_VOZ, secoes, CTA,
             os.path.join(AQUI, '..', '..', '..', 'posts', '2027-01', 'reels', 'e5-lotes-de-piso-voz-sany.mp4'))
