"""Story 12:00 de 15/12/2026 — jornada: STF tem 4 votos a 0 por manter as 42 h em 16/12; votação acaba hoje à noite."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — JORNADA: STF 4 A 0 PELAS 42 HORAS EM 16/12 =================
def story_jornada_vespera():
    tab = tabela([("Votos até 14/12", "4 a 0 por manter"), ("Votação no STF", "até a noite de 15/12"),
                  ("Sem acordo coletivo", "5 dias de até 8h24"), ("Rever acordo antigo", "90 dias")],
                 30, destaque=(0,))
    return story(f'''{kicker("JORNADA NA LOJA · STF", 26)}
  {titulo(["42 HORAS AMANHÃ:", "STF TEM 4 A 0"], 74, 900)}
  {sub("Ainda faltam votos, mas a data segue valendo: 42 horas e duas folgas pagas por semana a partir de 16/12.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Hoje: <b>feche a escala de 42 h e ajuste o ponto.</b></p>''',
      'Fonte: Agência Brasil e Estadão, 14/12', 80)


itens = [("story-1200-jornada-stf-4-a-0", story_jornada_vespera(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-15-12')
asyncio.run(renderizar(itens, saida))
