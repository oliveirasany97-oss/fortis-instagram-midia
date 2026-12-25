"""Story 12:00 de 25/12/2026 — reforma: comunicado conjunto Receita Federal/CGIBS (23/12) diz o que a loja faz em jan-fev/2027: destaque de teste da CBS (10,4%) e IBS (0,1%), Simples puro dispensado, conformidade sem multa até 28/02."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — REFORMA: JANEIRO E FEVEREIRO NA NOTA =================
# 23/12: comunicado conjunto RFB/CGIBS. A partir de 1º/01/2027 a nota traz CBS 10,4% e IBS 0,1% só como teste, sem recolher até 28/02.
# Simples Nacional "puro" não precisa destacar até 28/02. Programa de Conformidade prorrogado até 28/02 (sem responsabilização por erro, com evolução contínua).
# Créditos de PIS/Cofins de jan e fev/2027 poderão abater a CBS devida a partir de março.
def story_jan_fev_nota():
    tab = tabela([("CBS na nota (teste)", "10,4%"), ("IBS na nota (teste)", "0,1%"),
                  ("Simples Nacional puro", "não destaca"), ("Erro até 28/02, corrigindo", "sem multa")],
                 30, destaque=(0,))
    return story(f'''{kicker("REFORMA TRIBUTÁRIA · CGIBS", 26)}
  {titulo(["A NOTA DE JANEIRO", "JÁ MUDA NO TESTE"], 74, 900)}
  {sub("Comunicado de 23/12: de 1º/01 a 28/02 a nota mostra CBS e IBS só como teste, sem pagar. A cobrança começa em 1º/03.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Use janeiro para treinar: <b>peça ao contador para revisar o cadastro fiscal dos produtos.</b></p>''',
      'Fonte: CGIBS e Folhapress (23/12/2026)', 80)


itens = [("story-1200-nota-jan-fev", story_jan_fev_nota(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-25-12')
asyncio.run(renderizar(itens, saida))
