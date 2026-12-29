"""Story 12:00 de 29/12/2026 — notícia do mercado: INCC-M de dezembro e fechamento de 2026 (FGV)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: INCC-M DEZEMBRO (FGV) =================
def story_inccm_dezembro():
    tab = tabela([("INCC-M de dezembro", "0,22%"), ("Materiais e equipamentos", "0,28%"),
                  ("Serviços", "0,35%"), ("Acumulado de 2026", "6,78%")],
                 30, destaque=(3,))
    return story(f'''{kicker("MERCADO MATCON · FGV", 26)}
  {titulo(["OBRA FECHA 2026", "6,78% MAIS CARA"], 74, 900)}
  {sub("O custo da construção subiu 0,22% em dezembro, ante 0,30% em novembro. Nos materiais, a alta caiu de 0,39% para 0,28%.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Ano novo, tabela nova: <b>confira se seus preços acompanharam os custos de 2026.</b></p>''',
      'Fonte: FGV/IBRE, INCC-M dez/2026 · via InfoMoney e O Povo', 80)


itens = [("story-1200-inccm-dezembro", story_inccm_dezembro(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-29-12')
asyncio.run(renderizar(itens, saida))
