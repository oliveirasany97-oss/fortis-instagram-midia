"""Story 12:00 de 01/01/2027 — mercado: Novo Caged de novembro/2026 (MTE, 30/12): construção fecha 41.933 vagas (-1,33%), comércio abre 55.969; Brasil -12.751, 1º saldo negativo de 2026."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: CAGED NOVEMBRO, OBRA DEMITE =================
# Novo Caged (MTE, divulgado 30/12/2026): nov/2026 saldo -12.751; construção -41.933 (-1,33%);
# comércio +55.969; construção jan-nov +152.354 (+5,16%). Confirmado em Agência Gov e Mercado & Consumo.
def story_caged_nov():
    tab = tabela([("Construção em novembro", "−41.933"), ("Comércio em novembro", "+55.969"),
                  ("Construção no ano (jan-nov)", "+152.354"), ("Brasil em novembro", "−12.751")],
                 30, destaque=(0,))
    return story(f'''{kicker("MERCADO MATCON · MTE", 26)}
  {titulo(["A OBRA DEMITIU", "EM NOVEMBRO"], 74, 900)}
  {sub("Novo Caged (30/12): a construção fechou 41,9 mil vagas (−1,33%) e puxou o 1º saldo negativo do ano no país.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Menos gente na obra: <b>compre para janeiro pelo giro real, não pelo pico do ano.</b></p>''',
      'Fonte: Novo Caged (MTE) · Agência Gov', 80)


itens = [("story-1200-caged-novembro", story_caged_nov(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2027-01', 'dia-01-01')
asyncio.run(renderizar(itens, saida))
