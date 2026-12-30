"""Story 12:00 de 30/12/2026 — notícia do mercado: ABRAMAT revisa queda do faturamento da indústria em 2026 (Pulso ABRAMAT dez/2026)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: ABRAMAT REVISA 2026 PARA -2,8% =================
def story_abramat_dezembro():
    tab = tabela([("Previsão de 2026 (era −1,3%)", "−2,8%"), ("Janeiro a novembro", "−3,0%"),
                  ("Acabamento (jan-nov)", "−3,1%"), ("Novembro ante outubro", "+2,5%")],
                 30, destaque=(0,))
    return story(f'''{kicker("MERCADO MATCON · ABRAMAT", 26)}
  {titulo(["INDÚSTRIA PIORA", "A CONTA DE 2026"], 74, 900)}
  {sub("Fabricantes agora esperam queda de 2,8% nas vendas reais do ano. Novembro reagiu, mas 2026 segue no vermelho.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Mercado fraco: <b>compre pelo giro e segure o estoque de acabamento.</b></p>''',
      'Fonte: Pulso ABRAMAT dez/2026 · via Revista Anamaco', 80)


itens = [("story-1200-abramat-revisa-2026", story_abramat_dezembro(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-30-12')
asyncio.run(renderizar(itens, saida))
