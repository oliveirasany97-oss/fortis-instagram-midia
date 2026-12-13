"""Story 12:00 de 13/12/2026 — mercado: Sinapi novembro (IBGE), custo da construção +0,23%, menor taxa do ano."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: SINAPI NOVEMBRO (IBGE) =================
def story_sinapi_novembro():
    tab = tabela([("Custo da obra no mês", "+0,23%"), ("Materiais no mês", "+0,28%"),
                  ("Materiais em 12 meses", "+5,60%"), ("Metro quadrado", "R$ 2.010,15")],
                 30, destaque=(1,))
    return story(f'''{kicker("MERCADO MATCON · IBGE", 26)}
  {titulo(["CUSTO DA OBRA:", "MENOR ALTA DO ANO"], 74, 900)}
  {sub("Em novembro, construir ficou 0,23% mais caro, a menor taxa de 2026. Materiais subiram 0,28% e a mão de obra, 0,16%.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Preço mais calmo: <b>negocie prazo com o fornecedor e reforce o estoque de giro.</b></p>''',
      'Fonte: IBGE (Sinapi) e Monitor Mercantil, 11/12/2026', 80)


itens = [("story-1200-sinapi-novembro", story_sinapi_novembro(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-13-12')
asyncio.run(renderizar(itens, saida))
