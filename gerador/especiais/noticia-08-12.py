"""Story 12:00 de 08/12/2026 — notícia do mercado: vendas de cimento em novembro (SNIC)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: CIMENTO NOVEMBRO (SNIC) =================
def story_cimento_nov():
    tab = tabela([("Novembro de 2026", "5,28 mi t"), ("Contra novembro de 2025", "−4,4%"),
                  ("Sudeste e Sul", "−6,2%"), ("Acumulado jan–nov", "−0,2%")], 32, destaque=(1,))
    return story(f'''{kicker("MERCADO MATCON · SNIC", 26)}
  {titulo(["CIMENTO VENDE", "4,4% MENOS"], 88, 900)}
  {sub("Chuva no Sudeste e no Sul e crédito caro seguraram obras.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">No pedido de dezembro, <b>compre pelo giro real e peça entregas menores.</b></p>''',
      'Fonte: SNIC, nov/2026 · via Agência iNFRA e Terra', 80)


itens = [("story-1200-cimento-novembro", story_cimento_nov(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-08-12')
asyncio.run(renderizar(itens, saida))
