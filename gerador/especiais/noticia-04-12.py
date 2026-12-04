"""Story 12:00 de 04/12/2026 — reforma tributária: prazo para desistir do Simples híbrido (IBS/CBS fora do DAS) até 20/12/2026."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — REFORMA: DESISTÊNCIA DO SIMPLES HÍBRIDO =================
def story_simples_hibrido():
    tab = tabela([("Escolheram o híbrido", "1,1 milhão"), ("Prazo para desistir", "até 20/12"),
                  ("Vale a partir de", "01/01/2027"), ("Depois de cancelar", "não volta")],
                 30, destaque=(1,))
    return story(f'''{kicker("REFORMA TRIBUTÁRIA · RECEITA", 26)}
  {titulo(["SIMPLES HÍBRIDO:", "DECIDA ATÉ 20/12"], 74, 900)}
  {sub("Quem optou por pagar CBS e IBS fora do DAS em 2027 ainda pode desistir, no portal da Receita Federal.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Vende muito para empresa e obra? <b>Faça a conta com o contador antes do dia 20.</b></p>''',
      'Fonte: Agência Gov, 26/11/2026', 80)


itens = [("story-1200-simples-hibrido-prazo", story_simples_hibrido(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-04-12')
asyncio.run(renderizar(itens, saida))
