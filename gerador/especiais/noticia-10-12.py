"""Story 12:00 de 10/12/2026 — reforma: Senado aprova alíquota de referência da CBS de 10,5% para 2027."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — REFORMA: CBS 10,5% EM 2027 (SENADO) =================
def story_cbs_aliquota():
    tab = tabela([("Alíquota da CBS 2027", "10,5%"), ("Cálculo do TCU", "11,3%"),
                  ("Sai da nota", "PIS e Cofins"), ("Começa em", "01/01/2027")],
                 30, destaque=(0,))
    return story(f'''{kicker("REFORMA TRIBUTÁRIA · SENADO", 26)}
  {titulo(["CBS DE 2027", "FICA EM 10,5%"], 74, 900)}
  {sub("O Senado aprovou em 9/12 a alíquota de referência do imposto que troca PIS e Cofins. Segue para promulgação.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Peça ao contador para <b>simular o preço com a CBS e revisar o cadastro fiscal.</b></p>''',
      'Fonte: Agência Senado e CNN Brasil, 09/12/2026', 80)


itens = [("story-1200-cbs-aliquota-2027", story_cbs_aliquota(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-10-12')
asyncio.run(renderizar(itens, saida))
