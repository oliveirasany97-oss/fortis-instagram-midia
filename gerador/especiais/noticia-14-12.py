"""Story 12:00 de 14/12/2026 — mercado: INCC do IGP-DI de novembro (FGV), materiais e equipamentos +0,26% (era +0,54% em outubro)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: INCC-DI NOVEMBRO (FGV) =================
def story_incc_di_novembro():
    tab = tabela([("Materiais e equipamentos", "+0,26%"), ("Materiais em outubro", "+0,54%"),
                  ("Custo da obra (INCC)", "+0,19%"), ("Mão de obra", "+0,12%")],
                 30, destaque=(0,))
    return story(f'''{kicker("MERCADO MATCON · FGV", 26)}
  {titulo(["ALTA DO MATERIAL", "CAIU PELA METADE"], 74, 900)}
  {sub("No IGP-DI de novembro, materiais e equipamentos subiram 0,26%. Em outubro, tinham subido 0,54%.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Reajuste chegando? <b>Peça ao fornecedor a justificativa por produto antes de aceitar a tabela nova.</b></p>''',
      'Fonte: FGV Ibre (IGP-DI) e IstoÉ Dinheiro, 07/12/2026', 80)


itens = [("story-1200-incc-di-novembro", story_incc_di_novembro(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-14-12')
asyncio.run(renderizar(itens, saida))
