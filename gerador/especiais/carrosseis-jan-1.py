"""Carrosséis de 05, 07, 12 e 14/01/2027 (Digital Growth 2027: 2 por semana, terça e quinta, 10:30)."""
import asyncio, importlib.util, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
from kit import *
import kit
kit.CSS += '.check{text-align:left}.check b{text-align:left}'
_s = importlib.util.spec_from_file_location('b22', os.path.join(AQUI, 'lote-22-11-a-06-12.py')); _b = importlib.util.module_from_spec(_s); _s.loader.exec_module(_b)
_b.titulo = lambda l, fs, mx=920, lh=1.15: kit.titulo(l, fs, mx, lh)
capa, slide, fim = _b.capa, _b.slide, _b.fim
P = (W, H)
C = {
 'repor-depois-do-balanco': [
  capa('COMPRAS', ["ESTOQUE CONTADO.", "O QUE COMPRAR", "PRIMEIRO?"], "Quatro filtros antes de fechar<br>o primeiro pedido do ano.", 100),
  slide('ANTES DE PEDIR', ["PASSE POR", "QUATRO FILTROS"], [("Está mesmo faltando?", "Confira o segundo endereço e o que está separado"), ("Sai todo mês?", "Olhe a venda dos últimos 90 dias, não a de ontem"), ("Tem pedido a caminho?", "Compra em aberto também é estoque"), ("Quanto tempo demora?", "Prazo longo pede pedido mais cedo")], 88),
  fim(["ORDEM DA", "PRIMEIRA COMPRA"], [("Primeiro", "O que vende sempre e já acabou"), ("Depois", "O que vende sempre e está no fim"), ("Por último", "Novidade e oportunidade do representante")], 'Mande para quem faz <b>as compras da sua loja.</b>', 90)],
 'vendedor-virou-gerente': [
  capa('LIDERANÇA', ["O MELHOR", "VENDEDOR VIROU", "GERENTE. E AGORA?"], "Vender bem e cuidar da equipe<br>são trabalhos diferentes.", 96),
  slide('NOS PRIMEIROS 30 DIAS', ["DEIXE QUATRO", "PONTOS CLAROS"], [("O que ele decide sozinho", "Desconto, troca, escala: até onde vai"), ("O que ele deixa de fazer", "Se continuar vendendo o dia todo, ninguém lidera"), ("Como ele será medido", "Pelo resultado da equipe, não pela venda dele"), ("Quando vocês conversam", "Um horário fixo por semana, só para isso")], 88),
  fim(["SINAIS DE QUE", "FALTA APOIO"], [("Ele resolve tudo sozinho", "A equipe parou de aprender"), ("Ele evita cobrar os colegas", "Ontem eram pares, hoje ele lidera"), ("Ele leva tudo para você", "O limite de decisão não ficou claro")], 'Quem ensinou o seu gerente <b>a ser gerente?</b>', 90)],
 'comprador-de-ferias': [
  capa('EQUIPE E COMPRAS', ["O COMPRADOR", "SAIU DE FÉRIAS.", "E AGORA?"], "Janeiro mostra se a compra<br>tem processo ou só tem dono.", 100),
  slide('PASSE ANTES', ["QUATRO COISAS", "NO PAPEL"], [("Pedidos em aberto", "Fornecedor, previsão e quem recebe"), ("Itens que não podem faltar", "Lista curta, com o mínimo de cada um"), ("Contatos e condições", "Representante, prazo e pedido mínimo"), ("Limite de quem fica", "Até que valor compra sem consultar")], 88),
  fim(["SE NÃO DÁ PARA", "PASSAR, É RISCO"], [("Só ele sabe o preço?", "Anote o último custo pago"), ("Só ele fala com o fornecedor?", "Apresente o substituto antes"), ("Só ele sabe o que falta?", "A lista precisa ser da loja")], 'Na sua loja, <b>quem compra quando ele falta?</b>', 88)],
 'antes-de-trocar-de-sistema': [
  capa('TECNOLOGIA', ["ANTES DE TROCAR", "DE SISTEMA,", "ORGANIZE ISTO"], "Sistema novo com cadastro velho<br>repete o problema.", 98),
  slide('A BASE', ["O QUE VEM", "ANTES DA TROCA"], [("Cadastro limpo", "Um produto, um código, uma unidade de venda"), ("Estoque conferido", "Comece pelos itens que mais vendem"), ("Responsável por etapa", "Quem pede, quem aprova, quem recebe"), ("Rotina escrita", "Se muda a cada pessoa, o sistema não segura")], 88),
  fim(["PERGUNTE AO", "FORNECEDOR"], [("Quem treina a equipe?", "E por quanto tempo depois da entrada"), ("Como saem os meus dados?", "Se eu trocar de novo, levo o quê?"), ("O que ele não faz?", "A resposta clara evita surpresa")], 'O que mais trava <b>o sistema da sua loja hoje?</b>', 92)],
}
D = dict(zip(C, ['05-01', '07-01', '12-01', '14-01']))
if __name__ == '__main__':
    for n, a in C.items():
        print('==', n); asyncio.run(renderizar([(f'1030-{n}-{i+1}', x, P) for i, x in enumerate(a)], f'posts/2027-01/dia-{D[n]}'))
