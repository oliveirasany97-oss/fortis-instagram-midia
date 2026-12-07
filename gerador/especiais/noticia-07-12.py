"""Story 12:00 de 07/12/2026 — reforma tributária: novo regulamento da CBS e do IBS (Decreto 13.194/2026 e Resolução CGIBS 23/2026)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — REFORMA: REGULAMENTO CBS/IBS 2.0 =================
def story_regulamento_cbs():
    tab = tabela([("Nota emitida com erro", "pode substituir"), ("Crédito do estoque", "cálculo por item"),
                  ("Guardar o cálculo", "5 anos"), ("Brinde", "só com fim comercial")],
                 30, destaque=(1,))
    return story(f'''{kicker("REFORMA TRIBUTÁRIA · RECEITA", 26)}
  {titulo(["REGRAS DA CBS", "FORAM AJUSTADAS"], 74, 900)}
  {sub("Decreto 13.194 e Resolução CGIBS 23, de 02/12/2026, já valem. Não criam imposto, mas mudam a rotina da nota e do crédito.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Para não perder crédito: <b>faça o inventário item a item com o contador.</b></p>''',
      'Fonte: Receita Federal e Fenacon, 02-03/12/2026', 80)


itens = [("story-1200-regulamento-cbs-ibs", story_regulamento_cbs(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-07-12')
asyncio.run(renderizar(itens, saida))
