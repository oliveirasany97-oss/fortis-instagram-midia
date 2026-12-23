"""Story 12:00 de 23/12/2026 — notícia do mercado: INCC-10 de dezembro (FGV)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: INCC-10 DEZEMBRO (FGV) =================
def story_incc10_dezembro():
    tab = tabela([("INCC-10 de dezembro", "0,24%"), ("Materiais e equipamentos", "0,32%"),
                  ("Serviços", "0,24%"), ("Mão de obra", "0,15%")],
                 30, destaque=(1,))
    return story(f'''{kicker("MERCADO MATCON · FGV", 26)}
  {titulo(["MATERIAL SOBE,", "MAS MAIS DEVAGAR"], 74, 900)}
  {sub("O custo da obra subiu 0,24% em dezembro, ante 0,33% em novembro. Nos materiais, a alta caiu de 0,48% para 0,32%.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Alta menor ainda é alta: <b>cote com 2 fornecedores antes da compra de janeiro.</b></p>''',
      'Fonte: FGV/IBRE, INCC-10 dez/2026 · via Brasil 247 e Agora RN', 80)


itens = [("story-1200-incc10-dezembro", story_incc10_dezembro(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-23-12')
asyncio.run(renderizar(itens, saida))
