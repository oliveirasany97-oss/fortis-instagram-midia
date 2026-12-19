"""Story 12:00 de 19/12/2026 — reforma: prazos nacionais para cancelar NF-e e NFC-e (Ato Conjunto RFB/CGIBS 12, de 9/12/2026, DOU 14/12)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — REFORMA: PRAZO PARA CANCELAR NOTA =================
# Ato Conjunto 12/2026: NF-e art. 12, I, a (24 h); NFC-e art. 21, I (30 min); prazos de cancelamento valem de 1º/01/2028.
def story_cancelar_nota():
    tab = tabela([("NF-e (nota da venda)", "até 24 horas"), ("NFC-e (cupom do caixa)", "até 30 minutos"),
                  ("Valem em todo o país", "a partir de 2028"), ("Ano para se ajustar", "2027")],
                 30, destaque=(1,))
    return story(f'''{kicker("REFORMA TRIBUTÁRIA · RECEITA", 26)}
  {titulo(["NOTA ERRADA: PRAZO", "ÚNICO PARA CANCELAR"], 70, 900)}
  {sub("Um só ato reúne as regras de 18 notas fiscais eletrônicas. O prazo para cancelar fica igual em todo o país.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Treine o caixa para conferir a nota na hora e <b>veja com o contador se o seu sistema já segue esses prazos.</b></p>''',
      'Fonte: Receita Federal e CGIBS, Ato Conjunto 12/2026', 80)


itens = [("story-1200-prazo-cancelar-nota", story_cancelar_nota(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-19-12')
asyncio.run(renderizar(itens, saida))
