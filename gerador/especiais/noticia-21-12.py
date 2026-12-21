"""Story 12:00 de 21/12/2026 — reforma: proposta de adiar CBS/IBS para 1º/03/2027 (acordo levado ao STF em 19/12, ainda SEM homologação)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — REFORMA: PEDIDO DE ADIAMENTO =================
# STF negou o adiamento em 18/12 (7 a 3). Em 19/12 a Fazenda propôs 1º/03/2027. Até o STF homologar, vale 1º/01/2027.
def story_adiamento():
    tab = tabela([("Data que vale hoje", "1º de janeiro"), ("Data proposta", "1º de março"),
                  ("Situação do pedido", "aguarda o STF"), ("PIS e Cofins, se adiar", "até 28/02")],
                 30, destaque=(0,))
    return story(f'''{kicker("REFORMA TRIBUTÁRIA · STF", 26)}
  {titulo(["ADIAMENTO DA CBS", "DEPENDE DO STF"], 78, 900)}
  {sub("A Fazenda aceitou adiar em 60 dias a cobrança da CBS e do IBS. Só vale se o Supremo aprovar o acordo.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Não pare a preparação: <b>combine com o contador e o sistema da loja as duas datas, janeiro e março.</b></p>''',
      'Fonte: InfoMoney (19/12) e Fenacon (21/12/2026)', 80)


itens = [("story-1200-adiamento-cbs-ibs", story_adiamento(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-21-12')
asyncio.run(renderizar(itens, saida))
