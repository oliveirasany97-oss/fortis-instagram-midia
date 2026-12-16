"""Story 12:00 de 16/12/2026 — jornada: STF encerra o julgamento (7 a 3) e as 42 h valem a partir de hoje."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — JORNADA: STF CONFIRMA, 42 HORAS VALEM HOJE =================
def story_jornada_vale_hoje():
    tab = tabela([("Teto por semana", "42 h (era 44 h)"), ("Folgas pagas", "2 na mesma semana"),
                  ("8h24/dia sem extra", "até 15/12/2027"), ("Próxima queda", "40 h em dez/2027")],
                 30, destaque=(0,))
    return story(f'''{kicker("JORNADA NA LOJA · STF", 26)}
  {titulo(["42 HORAS: AGORA", "ESTÁ VALENDO"], 74, 900)}
  {sub("O STF encerrou ontem o julgamento e, por 7 a 3, manteve a data. A regra nova vale a partir de hoje, sem corte de salário.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Sem acordo coletivo, <b>confira no ponto se ninguém passa de 8h24 por dia.</b></p>''',
      'Fonte: Estadão/Terra e InfoMoney, 15/12', 80)


itens = [("story-1200-jornada-42h-vale-hoje", story_jornada_vale_hoje(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-16-12')
asyncio.run(renderizar(itens, saida))
