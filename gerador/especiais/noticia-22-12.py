"""Story 12:00 de 22/12/2026 — reforma: STF homologa (21/12) acordo e CBS/IBS/IS passam a valer em 1º/03/2027; destaque leva ao plenário físico, decisão segue valendo."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — REFORMA: ADIAMENTO HOMOLOGADO =================
# 21/12: decisão individual no STF homologou o acordo União/CGIBS/entidades. Cobrança de CBS, IBS e Seletivo vai para 1º/03/2027.
# Jan e fev/2027: seguem PIS, Cofins, IPI, ICMS e ISS. Pedido de destaque leva o caso ao plenário físico (sem data), mas a decisão segue valendo.
def story_adiamento_homologado():
    tab = tabela([("Nova data da CBS e IBS", "1º de março"), ("Janeiro e fevereiro", "regra de 2026"),
                  ("Decisão provisória", "já vale"), ("Julgamento final", "sem data")],
                 30, destaque=(0,))
    return story(f'''{kicker("REFORMA TRIBUTÁRIA · STF", 26)}
  {titulo(["CBS E IBS FICAM", "PARA MARÇO"], 78, 900)}
  {sub("Decisão no STF de 21/12 homologou o acordo que adia a cobrança. Até 28/02 seguem PIS, Cofins, IPI, ICMS e ISS.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">O plenário ainda vai julgar: <b>alinhe com o contador janeiro na regra atual e o sistema pronto para março.</b></p>''',
      'Fonte: Agência Brasil e JOTA (21/12/2026)', 80)


itens = [("story-1200-cbs-ibs-marco", story_adiamento_homologado(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-22-12')
asyncio.run(renderizar(itens, saida))
