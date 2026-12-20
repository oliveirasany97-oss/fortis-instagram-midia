"""Story 12:00 de 20/12/2026 — jornada: Portaria MTE 2.184/2026 (DOU extra 11/12) garante a remuneração mensal de quem ganha por hora, dia, tarefa ou peça."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — JORNADA: SALÁRIO DE QUEM GANHA POR HORA =================
# Portaria MTE 2.184/2026 altera a 2.041/2026 (art. 10): valor da hora, dia, tarefa ou peça ajustado para manter a remuneração mensal.
# Fontes: Gazeta do Povo (11/12/2026), A Crítica (11/12/2026), Machado Meyer (11/12/2026).
def story_salario_hora():
    tab = tabela([("Norma", "Portaria MTE 2.184/2026"), ("Publicada", "11/12/2026, já vale"),
                  ("Para quem", "pago por hora, dia ou peça"), ("Salário do mês", "não pode cair")],
                 30, destaque=(3,))
    return story(f'''{kicker("JORNADA NA LOJA · MTE", 26)}
  {titulo(["GANHA POR HORA?", "O SALÁRIO NÃO CAI"], 70, 900)}
  {sub("Com a jornada de 42 horas, o valor da hora, do dia ou da peça tem que subir para manter o mesmo salário no fim do mês.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Separe quem não é mensalista e <b>revise com o contador o valor da hora antes de fechar a folha de dezembro.</b></p>''',
      'Fonte: Ministério do Trabalho, Portaria 2.184/2026', 80)


itens = [("story-1200-salario-por-hora", story_salario_hora(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-20-12')
asyncio.run(renderizar(itens, saida))
