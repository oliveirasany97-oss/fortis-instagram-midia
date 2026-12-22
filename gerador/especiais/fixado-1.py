import asyncio,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
kit.CSS+='.check{text-align:left}.check b{text-align:left}'
P=(W,H)
def n(i): return kicker(f'{i} DE 5')
foto=f'<div class="k" style="width:560px;height:560px;border-radius:28px;overflow:hidden;border:2px solid #D9B579"><img src="{A}/sany-notebook.png" style="width:100%;height:100%;object-fit:cover;object-position:50% 0"></div>'
it=[
('fixado-1-tela-1',feed(kicker('PARA DONOS E GERENTES')+titulo(['SUA LOJA','VENDE.','E O DINHEIRO,','ONDE FICA?'],104)+sub('Compra, estoque, preço e equipe:<br>é aí que a gente olha.',36),b=.99),P),
('fixado-1-tela-2',feed(n(2)+titulo(['PARA QUEM É','ESTE PERFIL'],84)+card(lista([('Dono de loja','Quer enxergar a operação sem estar em tudo'),('Gerente','Cuida da equipe, do pátio e da meta'),('Comprador','Decide o que entra e quando repor')],36,27,num=False,w=790),pad='38px 40px 38px 60px',w=900)+sub('Tudo aqui é sobre loja de<br>material de construção.',32)),P),
('fixado-1-tela-3',feed(n(3)+titulo(['O QUE VOCÊ','VÊ AQUI'],84,lh=1.2)+card(tabela([('Problemas reais','de loja'),('Contas simples','compra e margem'),('Rotina de equipe','para usar na loja'),('FLOW e OBRAS','na prática')],33),w=900)+sub('Sem fórmula pronta.<br>Com o que dá para fazer amanhã.',32)),P),
('fixado-1-tela-4',feed(n(4)+titulo(['QUEM ESTÁ','POR TRÁS'],78)+foto+sub('<b style="color:#D9B579">Sâny Oliveira</b>, fundador da Fortís.<br>13 anos de varejo de material de construção.',32,60)),P),
('fixado-1-tela-5',feed(n(5)+titulo(['SIGA PARA VER','O PRÓXIMO','PROBLEMA DE LOJA','POR DENTRO'],80,lh=1.14)+sub('E conte nos comentários:<br>o que mais trava a sua loja hoje?',36),b=.9),P)]
asyncio.run(renderizar(it,'/home/claude/arte'))
