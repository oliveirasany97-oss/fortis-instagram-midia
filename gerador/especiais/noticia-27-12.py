"""Story 12:00 de 27/12/2026 — notícia do mercado: Sondagem da Indústria da Construção (CNI), dezembro/2026."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: SONDAGEM DA CONSTRUÇÃO (CNI) =================
def story_sondagem_cni():
    tab = tabela([("Compra de insumos (6 meses)", "43,4 pts"), ("Intenção de investir", "39,6 pts"),
                  ("Atividade em novembro", "43,3 pts"), ("Capacidade usada", "63%")],
                 28, destaque=(0,))
    return story(f'''{kicker("MERCADO MATCON · CNI", 26)}
  {titulo(["CONSTRUTORA VAI", "COMPRAR MENOS"], 80, 900)}
  {sub("Abaixo de 50 pontos é queda. Novembro foi o mais fraco para o mês desde 2016.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px"><b>Foque no cliente de reforma e pequena obra</b> e ajuste o pedido ao fornecedor.</p>''',
      'Fonte: CNI, Sondagem da Construção, dez/2026', 80)


itens = [("story-1200-sondagem-construcao-cni", story_sondagem_cni(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-27-12')
asyncio.run(renderizar(itens, saida))
