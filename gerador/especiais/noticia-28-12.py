"""Story 12:00 de 28/12/2026 — jornada: fiscalização do fim da 6x1 com dupla visita nos primeiros 90 dias."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — JORNADA: FISCAL COM DUPLA VISITA EM 90 DIAS =================
# MTE (página "Fim da escala 6x1", pergunta 37; Portaria MTE nº 2.041/2026; CLT art. 627):
# nos primeiros 90 dias contados de 16/12/2026 (2 folgas e limite de 42 h) vale a dupla visita:
# 1ª visita orienta e pode dar prazo; se continuar irregular, auto de infração. Não vale para falta de
# registro, fraude ou embaraço. Folgas e horas devidas desde 16/12/2026 podem ser cobradas.
# Fontes: gov.br/MTE; Jornal de Brasília (22/12/2026); Brasil de Fato (22/12/2026).
def story_fiscal():
    tab = tabela([("Prazo de orientação", "90 dias desde 16/12"), ("1ª visita do fiscal", "orienta e pode dar prazo"),
                  ("Se seguir irregular", "auto de infração"), ("Sem registro ou fraude", "autuação direta")],
                 30, destaque=(2,))
    return story(f'''{kicker("JORNADA NA LOJA · MTE", 26)}
  {titulo(["FISCAL DA 6X1:", "1ª VISITA ORIENTA"], 70, 900)}
  {sub("O Ministério do Trabalho vai usar a dupla visita na fiscalização das 2 folgas e das 42 horas semanais.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Deixe o <b>registro de ponto e a escala de folgas em dia</b>: horas devidas desde 16/12 podem ser cobradas.</p>''',
      'Fonte: MTE, Portaria nº 2.041/2026', 80)


itens = [("story-1200-fiscal-dupla-visita", story_fiscal(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-28-12')
asyncio.run(renderizar(itens, saida))
