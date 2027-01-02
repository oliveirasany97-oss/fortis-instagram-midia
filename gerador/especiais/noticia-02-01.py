"""Story 12:00 de 02/01/2027 — jornada/folha: Decreto 13.219/2026 fixa salário mínimo de 2027 em R$ 1.743 (hora R$ 8,30, divisor 210)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — JORNADA: SALÁRIO MÍNIMO 2027 E VALOR DA HORA =================
# Decreto nº 13.219, de 23/12/2026 (DOU edição extra), vigente desde 01/01/2027: R$ 1.743,00/mês,
# R$ 58,10/dia, R$ 8,30/hora (divisor 210) e R$ 8,72/hora a partir de 16/12/2027 (divisor 200).
# 2026: R$ 1.621,00 (+7,53%). Confirmado no texto do Planalto e na Agência Senado (28/12).
def story_minimo_2027():
    tab = tabela([("Por mês", "R$ 1.743,00"), ("Por dia", "R$ 58,10"),
                  ("Por hora (divisor 210)", "R$ 8,30"), ("Por hora desde 16/12/2027", "R$ 8,72")],
                 30, destaque=(2,))
    return story(f'''{kicker("JORNADA NA LOJA · DECRETO 13.219", 26)}
  {titulo(["PISO NOVO JÁ", "VALE NA FOLHA"], 74, 900)}
  {sub("Desde 1º de janeiro o salário mínimo é R$ 1.743 (+7,53%). A hora mínima agora é calculada sobre 210 horas no mês.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Piso da convenção pode ser maior: <b>revise com o contador a folha de janeiro.</b></p>''',
      'Fonte: Decreto 13.219/2026 (Planalto) · Agência Senado', 80)


itens = [("story-1200-salario-minimo-2027", story_minimo_2027(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2027-01', 'dia-02-01')
asyncio.run(renderizar(itens, saida))
