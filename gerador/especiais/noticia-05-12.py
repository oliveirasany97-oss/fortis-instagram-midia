"""Story 12:00 de 05/12/2026 — notícia do mercado: IPP de outubro (IBGE), preço na porta da fábrica."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: IPP OUTUBRO (IBGE) =================
def story_ipp_outubro():
    tab = tabela([("Indústria em outubro", "+0,98%"), ("Acumulado de 2026", "+6,06%"),
                  ("Borracha e plástico no ano", "+10,11%"), ("Metalurgia em outubro", "−1,74%")],
                 30, destaque=(3,))
    return story(f'''{kicker("MERCADO MATCON · IBGE", 26)}
  {titulo(["INDÚSTRIA SOBE", "PREÇO DE NOVO"], 74, 900)}
  {sub("3ª alta seguida da indústria. Plástico lidera no ano; aço e alumínio baratearam.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Use a queda do aço para <b>renegociar vergalhão</b> e confira a tabela de tubos e conexões antes de repor.</p>''',
      'Fonte: IBGE, IPP out/2026', 80)


itens = [("story-1200-ipp-outubro", story_ipp_outubro(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-05-12')
asyncio.run(renderizar(itens, saida))
