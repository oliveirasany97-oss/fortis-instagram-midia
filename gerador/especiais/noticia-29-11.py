"""Story 12:00 de 29/11/2026 — notícia do mercado: Confiança da Construção (FGV) cai em novembro."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — MERCADO: CONFIANÇA DA CONSTRUÇÃO NOVEMBRO (FGV) =================
def story_confianca_construcao():
    tab = tabela([("Outubro/2026", "90,7 pts"), ("Novembro/2026", "85,8 pts"),
                  ("Variação no mês", "−4,9 pts")],
                 30, destaque=(2,))
    return story(f'''{kicker("MERCADO MATCON · FGV", 26)}
  {titulo(["CONSTRUTOR MAIS", "CAUTELOSO"], 80, 900)}
  {sub("O Índice de Confiança da Construção da FGV caiu 4,9 pontos em novembro. Abaixo de 100, o setor está pessimista.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Obra grande pode atrasar: <b>foque no cliente de reforma e manutenção.</b></p>''',
      'Fonte: FGV Ibre, Sondagem da Construção, nov/2026', 80)


itens = [("story-1200-confianca-construcao-novembro", story_confianca_construcao(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-11', 'dia-29-11')
asyncio.run(renderizar(itens, saida))
