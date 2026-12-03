"""Story 12:00 de 03/12/2026 — jornada: EC 141/2026, 42 horas a partir de 16/12 e prazo do eSocial (15/01/2027)."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — JORNADA: 42 HORAS E PRAZO DO eSOCIAL =================
def story_jornada_esocial():
    tab = tabela([("Jornada máxima", "42 h/semana"), ("Folgas pagas", "2 por semana"),
                  ("Salário", "não pode cair"), ("Avisar no eSocial", "até 15/01/2027")],
                 30, destaque=(3,))
    return story(f'''{kicker("JORNADA NA LOJA · eSOCIAL", 26)}
  {titulo(["16 DE DEZEMBRO:", "A ESCALA MUDA"], 74, 900)}
  {sub("Emenda Constitucional 141/2026: toda loja com registrado atualiza o contrato no eSocial, até quem já faz 5x2.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Feche a escala nova e <b>peça ao contador o S-2206.</b></p>''',
      'Fonte: eSocial/gov.br, 27/11/2026', 80)


itens = [("story-1200-jornada-42h-esocial", story_jornada_esocial(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-03-12')
asyncio.run(renderizar(itens, saida))
