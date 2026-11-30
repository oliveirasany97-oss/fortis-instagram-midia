"""Story 12:00 de 30/11/2026 — notícia do mercado: Sondagem da Indústria da Construção (CNI) de outubro."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: ATIVIDADE DA CONSTRUÇÃO OUTUBRO (CNI) =================
def story_atividade_construcao():
    tab = tabela([("Nível de atividade", "45,6 → 44,2"), ("Uso da capacidade", "68% → 64%"),
                  ("Emprego no setor", "45,3 → 44,3")],
                 30, destaque=(0,))
    return story(f'''{kicker("MERCADO MATCON · CNI", 26)}
  {titulo(["OBRA ANDOU MAIS", "DEVAGAR EM OUTUBRO"], 74, 900)}
  {sub("A Sondagem da Construção da CNI mostra o pior outubro para a atividade do setor desde 2016. Abaixo de 50 pontos, é queda.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Obra mais lenta pede compra no ritmo da venda: <b>estoque parado é dinheiro preso.</b></p>''',
      'Fonte: CNI, Sondagem Indústria da Construção, out/2026', 80)


itens = [("story-1200-atividade-construcao-outubro", story_atividade_construcao(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-11', 'dia-30-11')
asyncio.run(renderizar(itens, saida))
