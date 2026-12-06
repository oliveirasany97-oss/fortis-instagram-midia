"""Story 12:00 de 06/12/2026 — notícia do mercado: PIB do 3º trimestre (IBGE), construção cresce 2,0%."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: PIB 3º TRIMESTRE (IBGE) =================
def story_pib_3tri():
    tab = tabela([("PIB do Brasil", "−0,4%"), ("Construção", "+2,0%"),
                  ("Investimento (FBCF)", "−0,7%"), ("Taxa de investimento", "16,8% do PIB")],
                 30, destaque=(1,))
    return story(f'''{kicker("MERCADO MATCON · IBGE", 26)}
  {titulo(["A OBRA CRESCE", "COM PIB EM QUEDA"], 74, 900)}
  {sub("3º trimestre de 2026 contra o 2º: a economia recuou, mas a construção avançou 2,0%.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Obra andando pede reposição: <b>não deixe faltar item de giro</b> e cuide do prazo para construtor e pedreiro.</p>''',
      'Fonte: IBGE, Contas Nacionais 3º tri/2026', 80)


itens = [("story-1200-pib-3tri-construcao", story_pib_3tri(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-06-12')
asyncio.run(renderizar(itens, saida))
