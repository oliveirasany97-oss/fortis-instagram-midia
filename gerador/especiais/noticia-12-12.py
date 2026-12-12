"""Story 12:00 de 12/12/2026 — jornada: PGR pede nova data para as 42 h; STF vota a transição em 14 e 15/12."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — JORNADA: STF VOTA A TRANSIÇÃO DAS 42 HORAS =================
def story_jornada_stf():
    tab = tabela([("Regra de hoje", "42 h a partir de 16/12"), ("PGR (11/12)", "pediu outra data"),
                  ("STF vota", "14 e 15/12"), ("Sem acordo coletivo", "5x2 até 8h24/dia")],
                 30, destaque=(2,))
    return story(f'''{kicker("JORNADA NA LOJA · STF", 26)}
  {titulo(["42 HORAS EM 16/12:", "STF DECIDE ANTES"], 74, 900)}
  {sub("Por enquanto, o teto cai de 44 para 42 horas na quarta, 16/12. A PGR pediu outra data e o STF vota a transição antes.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Deixe a escala de 42 h pronta e <b>confirme com o contador no dia 16.</b></p>''',
      'Fonte: STF e Folha, 11/12/2026', 80)


itens = [("story-1200-jornada-stf-transicao", story_jornada_stf(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-12-12')
asyncio.run(renderizar(itens, saida))
