"""Story 12:00 de 26/12/2026 — notícia do mercado: Confiança da Construção (FGV) de dezembro, menor desde 2021."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: CONFIANÇA DA CONSTRUÇÃO DEZEMBRO (FGV) =================
def story_confianca_construcao():
    tab = tabela([("Novembro/2026", "85,8 pts"), ("Dezembro/2026", "85,4 pts"),
                  ("Obras contratadas", "85,9 pts")],
                 30, destaque=(1,))
    return story(f'''{kicker("MERCADO MATCON · FGV", 26)}
  {titulo(["CONSTRUTOR", "AINDA CAUTELOSO"], 80, 900)}
  {sub("A confiança das construtoras caiu de novo e é a menor desde 2021. As obras contratadas caem há 5 meses.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Início de 2027 tende a ser mais difícil: <b>compre no ritmo da venda e evite estoque parado.</b></p>''',
      'Fonte: FGV Ibre, Sondagem da Construção, dez/2026', 80)


itens = [("story-1200-confianca-construcao-dezembro", story_confianca_construcao(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-26-12')
asyncio.run(renderizar(itens, saida))
