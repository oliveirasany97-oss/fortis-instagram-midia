"""Story 12:00 de 11/12/2026 — notícia do mercado: PMC outubro (IBGE), vendas de material de construção."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: PMC OUTUBRO (IBGE) =================
def story_pmc_outubro():
    tab = tabela([("Outubro x setembro", "−4,2%"), ("Outubro x out/2025", "−10,4%"),
                  ("No ano (jan-out)", "−2,3%"), ("Varejo ampliado no mês", "−0,8%")],
                 30, destaque=(1,))
    return story(f'''{kicker("MERCADO MATCON · IBGE", 26)}
  {titulo(["VENDA DE MATERIAL", "10,4% MENOR"], 74, 900)}
  {sub("Em outubro as lojas de material venderam 10,4% menos que em outubro de 2025, e 4,2% menos que em setembro.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Giro fraco: <b>compre para o mês, não para o trimestre, e negocie prazo com o fornecedor.</b></p>''',
      'Fonte: IBGE, PMC out/2026 (08/12)', 80)


itens = [("story-1200-vendas-material-outubro", story_pmc_outubro(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-11-12')
asyncio.run(renderizar(itens, saida))
