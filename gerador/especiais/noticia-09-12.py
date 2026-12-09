"""Story 12:00 de 09/12/2026 — reforma tributária: programa de conformidade do IBS e da CBS para 2027 (Ato Conjunto RFB/CGIBS nº 9/2026)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — REFORMA: CONFORMIDADE 2027 (ATO CONJUNTO 9) =================
def story_conformidade_2027():
    tab = tabela([("Quem entra", "toda loja, automático"), ("Aviso do Fisco", "não abre fiscalização"),
                  ("Dúvida de regra", "sem multa, se justificada"), ("Vale até", "31/12/2027")],
                 30, destaque=(1,))
    return story(f'''{kicker("REFORMA TRIBUTÁRIA · RECEITA", 26)}
  {titulo(["AVISO DO FISCO", "NÃO É AUTUAÇÃO"], 74, 900)}
  {sub("Ato Conjunto nº 9, de 01/12/2026: em 2027, quem age de boa-fé com IBS e CBS ganha chance de corrigir.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Para ficar no programa: <b>responda todo aviso no prazo e corrija com o contador.</b></p>''',
      'Fonte: CGIBS, Ato Conjunto nº 9/2026', 80)


itens = [("story-1200-conformidade-2027", story_conformidade_2027(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-09-12')
asyncio.run(renderizar(itens, saida))
