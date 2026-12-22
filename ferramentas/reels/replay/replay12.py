"""E7, 05/01/2027 18:30. Material usado na loja sem lançamento. Replay | Problema | Dinheiro.
Conta (EXEMPLO ILUSTRATIVO): R$ 25 por dia x 26 dias = R$ 650.

CLIPES (Kling 2.6 Pro, 9:16, 5 s, sem áudio). Conferir quadro a quadro: sem letras inventadas (borrar), mão e produto coerentes.
Base: "Stylized 3D animation in the look of a clean low-poly video game, building materials store interior,
warm light, no text, no logos, no signs, plain navy polo shirt, vertical 9:16."
A: Base + "A store employee takes one plain white sealant tube from a full shelf, looks at it and walks away toward the back. Static camera."
B: Base + "Close-up of the same shelf with one empty gap where a white sealant tube was. Slow push in toward the gap."
C: Base + "The employee stands at the counter holding the white sealant tube and taps on a tablet with a blank screen, then nods."
"""
import os
from janeiro import *  # noqa
AQUI = os.path.dirname(os.path.abspath(__file__))
FALAS = [
 'Ele pegou um silicone para consertar a pia da loja.', 'Ninguém anotou.',
 'Replay. Hoje foi o silicone.', 'Amanhã, a lâmpada, a fita, a tinta da parede.',
 'Num exemplo de vinte e cinco reais por dia,', 'são seiscentos e cinquenta em vinte e seis dias.',
 'No inventário, isso vira furo sem explicação.',
 'O certo: saiu para uso da loja,', 'lança como uso interno, com nome e motivo.',
 'Quem anota isso na sua loja?']
FRASES = [
 'ELE PEGOU UM SILICONE **PARA CONSERTAR A PIA DA LOJA**.', '**NINGUÉM ANOTOU**.',
 'HOJE FOI **O SILICONE**.', 'AMANHÃ, A LÂMPADA, A FITA, **A TINTA DA PAREDE**.',
 'NUM EXEMPLO DE<br>**R$ 25 POR DIA**,', 'SÃO **R$ 650 EM 26 DIAS**.',
 'NO INVENTÁRIO, VIRA<br>**FURO SEM EXPLICAÇÃO**.',
 'O CERTO: SAIU PARA<br>**USO DA LOJA**,', 'LANÇA COMO **USO INTERNO**, COM NOME E MOTIVO.',
 'QUEM ANOTA ISSO NA SUA LOJA?']
INICIOS_VOZ = []  # preencher com a transcrição da voz final
def secoes(P):
    placar = hud_dinheiro('USO SEM LANÇAMENTO', [('POR DIA', 'R$ 25', 12, RED), ('EM 26 DIAS', 'R$ 650', 100, RED)])
    return [
     {'clipe': P('A.mp4'), 'frases': [0, 1], 'tags': {1: [tag('✕ SAIU SEM LANÇAR', 'ruim')]}},
     {'clipe': P('B.mp4'), 'frases': [2, 3], 'replay': True, 'tags': {3: [tag('✕ E ASSIM TODO DIA', 'ruim')]}},
     {'clipe': P('A.mp4'), 'frases': [4, 5, 6], 'replay': True, 'crop': zoom_crop(P('A.mp4')), 'hud': placar,
      'tags': {4: [selo_exemplo(610)], 5: [selo_exemplo(610)], 6: [selo_exemplo(610)]}},
     {'clipe': P('C.mp4'), 'frases': [7, 8], 'tags': {8: [tag('✓ USO INTERNO LANÇADO', 'ok')]}}]
CTA = cta_html('REPLAY DA LOJA', 'USOU NA LOJA?', 'LANÇA.', 'Quem anota isso na sua loja?')
LEGENDA = """Estoque na loja de material de construção: o material que a própria loja usa também precisa de lançamento.

Silicone, lâmpada, fita, tinta. Saiu para uso da loja, lança como uso interno, com nome e motivo. Os valores do vídeo são exemplo ilustrativo.

Quem anota isso na sua loja?

#materialdeconstrucao #lojadematerialdeconstrucao #varejomatcon #estoque #gestaodeloja"""
if __name__ == '__main__':
    produzir(os.path.join(AQUI, 'r12'), FALAS, FRASES, INICIOS_VOZ, secoes, CTA,
             os.path.join(AQUI, '..', '..', '..', 'posts', '2027-01', 'reels', 'e7-uso-interno-voz-sany.mp4'))
