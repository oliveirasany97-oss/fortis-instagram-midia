"""Story 12:00 de 02/12/2026 — notícia do mercado: CUB-SP de novembro (Sinduscon-SP)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: CUB-SP NOVEMBRO (SINDUSCON-SP) =================
def story_cub_novembro():
    tab = tabela([("CUB-SP em novembro", "+0,08%"), ("Materiais no mês", "−0,11%"),
                  ("Tinta látex PVA", "+2,28%"), ("Fio de cobre 750 V", "+1,41%")],
                 30, destaque=(1,))
    return story(f'''{kicker("MERCADO MATCON · SINDUSCON-SP", 26)}
  {titulo(["MATERIAL CAIU,", "MAS NEM TODO ITEM"], 74, 900)}
  {sub("O custo da obra paulista quase parou em novembro. Na média os materiais recuaram, porém tinta e fio subiram.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Média baixa não é preço baixo: <b>revise item por item antes de repor estoque.</b></p>''',
      'Fonte: Sinduscon-SP, CUB nov/2026', 80)


itens = [("story-1200-cub-sp-novembro", story_cub_novembro(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-02-12')
asyncio.run(renderizar(itens, saida))
