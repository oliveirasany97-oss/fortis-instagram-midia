"""Story 12:00 de 17/12/2026 — reforma: prazo maior para pagar CBS e IBS em 2027 (Ato Conjunto RFB/CGIBS 15, de 14/12/2026)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — REFORMA: PRAZO DE PAGAMENTO CBS/IBS 2027 =================
# Datas: último dia útil de fev (sex 26/02), mar (qua 31/03) e abr (sex 30/04) de 2027.
def story_prazo_cbs_ibs():
    tab = tabela([("CBS de janeiro: estimativa", "até 26/02"), ("CBS de janeiro: acerto", "até 31/03"),
                  ("IBS do 1º trimestre: acerto", "até 30/04"), ("Regra vale para", "jan a out/2027")],
                 30, destaque=(1,))
    return story(f'''{kicker("REFORMA TRIBUTÁRIA · RECEITA", 26)}
  {titulo(["CBS E IBS: MAIS", "PRAZO PARA PAGAR"], 74, 900)}
  {sub("Em 2027, a loja paga um valor estimado no mês seguinte à venda e acerta o saldo depois. A alíquota não muda.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Coloque as duas datas no fluxo de caixa e <b>confirme com o contador como fica no seu regime.</b></p>''',
      'Fonte: Receita Federal e CGIBS, Ato Conjunto 15/2026', 80)


itens = [("story-1200-prazo-cbs-ibs-2027", story_prazo_cbs_ibs(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-17-12')
asyncio.run(renderizar(itens, saida))
