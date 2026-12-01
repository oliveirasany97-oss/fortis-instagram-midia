"""Story 12:00 de 01/12/2026 — notícia do mercado: Novo Caged de outubro, emprego na construção."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: CAGED OUTUBRO, EMPREGO NA CONSTRUÇÃO =================
def story_caged_construcao():
    tab = tabela([("Construção em outubro", "−15.486 vagas"), ("Brasil, todos os setores", "+3.271 vagas"),
                  ("Construção, jan a out", "+193.494 vagas")],
                 30, destaque=(0,))
    return story(f'''{kicker("MERCADO MATCON · CAGED/MTE", 26)}
  {titulo(["OBRA FECHOU", "VAGAS EM OUTUBRO"], 74, 900)}
  {sub("O Novo Caged mostra que a construção civil demitiu mais do que contratou no mês. O ano segue positivo, mas o ritmo esfriou.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Menos gente na obra é sinal de compra menor: <b>ajuste o pedido e cuide do cliente ativo.</b></p>''',
      'Fonte: Novo Caged (MTE), out/2026', 80)


itens = [("story-1200-caged-construcao-outubro", story_caged_construcao(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-01-12')
asyncio.run(renderizar(itens, saida))
