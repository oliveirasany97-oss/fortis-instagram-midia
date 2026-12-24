"""Story 12:00 de 24/12/2026 — jornada: levantamento do MTE (16/12) sobre acordos e convenções coletivas fora da jornada de 42 h."""
import asyncio, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *


# ================= STORY 12:00 — JORNADA: CONVENÇÃO COLETIVA DESATUALIZADA =================
# MTE, 16/12/2026 (dados de 15/12): 37.405 instrumentos vigentes, 17.365 (46,4%) com cláusula incompatível com a EC 141.
# Comércio: 4.842 instrumentos, 1.748 com necessidade de adequação.
# Fontes: Agência Gov/EBC (16/12/2026), Band (16/12/2026), O Fluminense (21/12/2026).
def story_convencao():
    tab = tabela([("Acordos analisados", "37.405"), ("Precisam de ajuste", "46,4%"),
                  ("No comércio", "1.748 de 4.842"), ("Ponto a checar", "44 h, 220 h, 6x1")],
                 30, destaque=(1,))
    return story(f'''{kicker("JORNADA NA LOJA · MTE", 26)}
  {titulo(["SUA CONVENÇÃO", "AINDA FALA EM 44 H?"], 70, 900)}
  {sub("O Ministério do Trabalho conferiu os acordos coletivos em vigor: quase metade ainda segue regras da jornada antiga.", 28, 90)}
  {card(tab)}
  <p class="cta k" style="font-size:32px;padding:0 80px">Peça ao contador a convenção do seu sindicato e <b>confira piso, hora extra e escala antes de janeiro.</b></p>''',
      'Fonte: MTE, levantamento de 16/12/2026', 80)


itens = [("story-1200-convencao-coletiva", story_convencao(), (SW, SH))]
saida = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-24-12')
asyncio.run(renderizar(itens, saida))
