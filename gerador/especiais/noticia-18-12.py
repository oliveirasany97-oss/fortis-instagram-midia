"""Story 12:00 de 18/12/2026 — notícia do mercado: projeção do PIB da construção 2027 (Sinduscon-SP e FGV Ibre)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: PROJEÇÃO CONSTRUÇÃO 2027 (SINDUSCON-SP/FGV) =================
def story_projecao_2027():
    tab = tabela([("Construção em 2026", "+1,4%"), ("Previsão para 2027", "+1,2%"),
                  ("Obras de empresas 2027", "+1,5%"), ("Obra das famílias 2027", "+0,5%")],
                 30, destaque=(3,))
    return story(f'''{kicker("MERCADO MATCON · FGV IBRE", 26)}
  {titulo(["2027 VEM DEVAGAR", "NA REFORMA DE CASA"], 74, 900)}
  {sub("A construção deve crescer pouco no ano que vem. A obra das famílias, cliente do balcão, cresce menos ainda.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Ano de giro curto: <b>compre para vender rápido e cuide do cliente de reforma.</b></p>''',
      'Fonte: Sinduscon-SP e FGV Ibre, dez/2026', 80)


itens = [("story-1200-projecao-construcao-2027", story_projecao_2027(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-18-12')
asyncio.run(renderizar(itens, saida))
