"""Story 12:00 de 31/12/2026 — reforma: Painel da Reforma Tributária (Receita Federal, dados até 27/12) mostra 80,3% das notas com destaque da CBS; 20% dos estabelecimentos ainda não destacam."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — REFORMA: 1 EM CADA 5 AINDA NÃO DESTACA A CBS =================
# Painel da Reforma Tributária (RFB), 30 dias até 27/12/2026: 80,3% das notas com CBS destacada (75,2% em 04/12).
# Estabelecimentos: 57,2% em todas as notas, 22,7% em parte, 20% em nenhuma. Divulgado pela Agência Brasil em 28/12.
def story_painel_cbs():
    tab = tabela([("Notas com CBS destacada", "80,3%"), ("Empresas: CBS em todas", "57,2%"),
                  ("Empresas: só em parte", "22,7%"), ("Empresas: em nenhuma", "20%")],
                 30, destaque=(3,))
    return story(f'''{kicker("REFORMA TRIBUTÁRIA · RECEITA", 26)}
  {titulo(["1 EM CADA 5 AINDA", "NÃO MOSTRA A CBS"], 74, 900)}
  {sub("Painel da Receita (até 27/12): em 1º/01 a nota já sai com CBS e IBS de teste, e muita empresa ainda não destaca.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Antes de abrir em janeiro: <b>emita uma nota de teste e confira com o contador.</b></p>''',
      'Fonte: Painel da Reforma (Receita) · Agência Brasil', 80)


itens = [("story-1200-painel-cbs-notas", story_painel_cbs(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-31-12')
asyncio.run(renderizar(itens, saida))
