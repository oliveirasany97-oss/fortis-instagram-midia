"""Lote de 08/12 a 29/12/2026 (gerado pela tarefa agendada de 15 dias, em 04/12/2026).

Contexto: de 01/12 a 14/12 roda o TESTE DE FREQUÊNCIA aprovado pelo Sâny em 28/11 (Instagram com 3 stories,
1 feed às 19:30 e 1 reel por dia). Por isso, de 08 a 14/12 este lote só completa os stories 06:00 e 18:00 que faltavam.
De 15/12 a 29/12 volta a grade completa (feed 10:30, 15:30, 19:30, 22:30; stories 18:00, 21:00 e 06:00 do dia seguinte),
preenchendo só os horários vazios (o resto já foi agendado em 28/11 com o conteúdo realocado do período de teste).
Uso: python3 gerador/especiais/lote-08-12-a-29-12.py [dia ...]   (sem argumento = todos; ex.: 15-12 16-12)
"""
import asyncio, importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from kit import *

_spec = importlib.util.spec_from_file_location('base22', os.path.join(AQUI, 'lote-22-11-a-06-12.py'))
_b = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_b)
capa, slide, fim, unico, conta, espelho, toda, tec, flow, obras, bomdia = (_b.capa, _b.slide, _b.fim, _b.unico, _b.conta,
                                                                          _b.espelho, _b.toda, _b.tec, _b.flow, _b.obras, _b.bomdia)

HT = '#materialdeconstrucao #lojadematerialdeconstrucao #varejomatcon'
CHAME = 'Quer ajuda para colocar isso em prática na sua loja? <b>Chame no direct.</b>'
F_TINTA = 'Fonte: fichas técnicas dos fabricantes (Coral, Suvinil)'
DIAS = {d: {} for d in [f'{n:02d}-12' for n in range(8, 31)]}


def T(cab_a, cab_b, *linhas):
    return [(f"<span class='h'>{cab_a}</span>", f"<span class='h'>{cab_b}</span>")] + list(linhas)


# ============================================================ BOM DIA, LOJISTA (story 06:00 do próprio dia)
BD = {
 '08-12': ('ideia-da-equipe', ["PEÇA UMA IDEIA", "À EQUIPE"], "Quem está no balcão vê o que você não vê. <b>Pergunte hoje, antes da primeira venda.</b>", "Ideia boa não tem cargo."),
 '09-12': ('respire-antes', ["RESPIRE ANTES", "DE RESPONDER"], "Cliente nervoso, fornecedor atrasado, vendedor errando: <b>a resposta calma resolve mais rápido.</b>", "Dono calmo, loja calma."),
 '10-12': ('prometa-menos', ["PROMETA MENOS,", "ENTREGUE MAIS"], "Prazo combinado com folga <b>e cumprido antes</b> vale mais que promessa bonita.", "Confiança se constrói no prazo."),
 '11-12': ('visite-deposito', ["VISITE O", "DEPÓSITO HOJE"], "Dez minutos com quem carrega e separa. <b>Pergunte o que atrapalha o trabalho deles.</b>", "A venda termina lá atrás."),
 '12-12': ('onde-a-loja-enche', ["FIQUE ONDE", "A LOJA ENCHE"], "No pico do sábado, <b>seu lugar é perto do balcão</b>, não no escritório.", "Equipe que vê o dono, acompanha."),
 '13-12': ('domingo-sem-planilha', ["UM DOMINGO", "SEM PLANILHA"], "Hoje a loja descansa e você também. <b>Os números esperam até amanhã.</b>", "Cabeça descansada decide melhor."),
 '14-12': ('decisao-adiada', ["UMA DECISÃO", "ADIADA A MENOS"], "Escolha uma decisão parada há semanas <b>e resolva até o meio-dia.</b>", "Pendência resolvida é energia de volta."),
 '15-12': ('confie-acompanhe', ["CONFIE, MAS", "ACOMPANHE"], "Delegou? <b>Combine quando vai conferir</b> e confira no dia combinado.", "Acompanhar não é desconfiar."),
 '16-12': ('arrume-a-mesa', ["ARRUME A", "SUA MESA"], "Papel acumulado é decisão esperando. <b>Separe: resolver, passar adiante, jogar fora.</b>", "Mesa limpa, cabeça leve."),
 '17-12': ('erro-de-ontem', ["APRENDA COM", "O ERRO DE ONTEM"], "Sem procurar culpado: <b>o que aconteceu e o que muda a partir de hoje?</b>", "Erro que ensina não se repete."),
 '18-12': ('mais-importante', ["MENOS URGENTE,", "MAIS IMPORTANTE"], "Antes do primeiro problema do dia, <b>reserve 30 minutos para o que faz a loja crescer.</b>", "O urgente sempre aparece sozinho."),
 '19-12': ('dezembro-calma', ["DEZEMBRO", "PEDE CALMA"], "Loja cheia, entrega apertada, cliente com pressa. <b>Quem lidera não corre: organiza.</b>", "Calma também se ensina."),
 '20-12': ('leia-10-paginas', ["LEIA 10", "PÁGINAS HOJE"], "Um livro, um artigo, uma ideia nova. <b>Dono que aprende leva a loja junto.</b>", "Aprender é investimento."),
 '21-12': ('semana-de-natal', ["SEMANA DE NATAL,", "EQUIPE ALINHADA"], "Horários, entregas e folgas combinados <b>hoje cedo, com todo mundo junto.</b>", "Semana combinada é semana tranquila."),
 '22-12': ('cuide-de-voce', ["CUIDE DE", "VOCÊ TAMBÉM"], "Água, almoço sentado e dez minutos de pausa. <b>A loja precisa de você inteiro.</b>", "Dono cansado erra mais."),
 '23-12': ('exemplo-no-detalhe', ["SEJA O EXEMPLO", "NO DETALHE"], "Pontualidade, uniforme, educação no telefone. <b>A equipe copia o que você faz.</b>", "Exemplo é a melhor regra."),
 '24-12': ('vespera-de-natal', ["VÉSPERA", "DE NATAL"], "Hoje muita gente sai mais cedo. <b>Agradeça a cada um antes de apagar as luzes.</b>", "Gratidão também fecha o ano."),
 '25-12': ('feliz-natal', ["FELIZ NATAL,", "LOJISTA"], "Hoje o balcão descansa. <b>Que a sua mesa esteja cheia de gente querida.</b>", "Um Natal de paz para você e sua família."),
 '26-12': ('ano-nao-acabou', ["O ANO AINDA", "NÃO ACABOU"], "Ainda dá tempo de <b>fechar pendências, cobrar e organizar janeiro.</b>", "Termine bem para começar melhor."),
 '27-12': ('3-metas-2027', ["ESCREVA 3 METAS", "PARA 2027"], "Simples e com número: <b>vender quanto, melhorar o quê, aprender o quê.</b>", "Meta escrita vira compromisso."),
 '28-12': ('gaveta-de-2026', ["LIMPE A GAVETA", "DE 2026"], "Orçamentos velhos, papéis soltos, recados esquecidos. <b>Resolva ou arquive hoje.</b>", "2027 merece gaveta vazia."),
 '29-12': ('reconheca-quem-cresceu', ["RECONHEÇA QUEM", "CRESCEU EM 2026"], "Um vendedor que melhorou, um conferente que assumiu mais. <b>Diga isso a ele, com palavras claras.</b>", "Reconhecimento segura talento."),
 '30-12': ('fica-em-2026', ["O QUE NÃO VAI", "PARA 2027"], "Escolha um hábito que atrasou a loja este ano <b>e deixe ele em 2026.</b>", "Ano novo começa com uma escolha."),
}
for d, (n, l, s, f) in BD.items():
    DIAS[d]['s0600'] = (n, bomdia(l, s, f, 98), f'Bom dia, lojista: {" ".join(l).title()} — {re.sub("<[^>]+>", "", s)} Dica de gestão para o dono de loja de material de construção')

# ============================================================ DIFERENÇA TÉCNICA (story 18:00)
TEC = {
 '08-12': ('esmalte-agua-solvente', ["ESMALTE BASE ÁGUA", "OU SOLVENTE?"], "Os dois protegem madeira e metal. <b>Cheiro e limpeza mudam.</b>",
           T('ESMALTE', 'COMO É', ("Base água", "cheiro baixo, limpa com água"), ("Base solvente", "dilui com aguarrás, cheiro forte")),
           'Casa com gente morando? <b>Base água incomoda menos.</b>', F_TINTA),
 '09-12': ('verniz-stain', ["VERNIZ", "OU STAIN?"], "Os dois protegem a madeira. <b>Só um forma película.</b>",
           T('PRODUTO', 'COMO PROTEGE', ("Verniz", "forma película sobre a madeira"), ("Stain", "penetra, sem formar película")),
           'Pergunte <b>a cada quanto tempo</b> o cliente quer renovar.', 'Fonte: fichas técnicas dos fabricantes (Sparlack, Montana)'),
 '10-12': ('bucha-nylon-drywall', ["BUCHA COMUM OU", "PARA DRYWALL?"], "Parede de gesso <b>não segura bucha de alvenaria.</b>",
           T('BUCHA', 'ONDE USAR', ("Nylon comum", "alvenaria e concreto"), ("Basculante ou metálica", "chapa de drywall")),
           'Peso grande no drywall pede <b>reforço previsto na estrutura.</b>', 'Fonte: fichas técnicas dos fabricantes (Fischer, Placo)'),
 '11-12': ('silicone-acetico-neutro', ["SILICONE ACÉTICO", "OU NEUTRO?"], "O cheiro de vinagre <b>já diz qual é qual.</b>",
           T('SILICONE', 'ONDE USAR', ("Acético", "vidro, cerâmica, box"), ("Neutro", "metal, pedra, espelho")),
           'Acético pode manchar pedra e atacar metal. <b>Na dúvida, neutro.</b>', 'Fonte: fabricantes de selantes (Soudal, Penosil, Pecol)'),
 '12-12': ('registro-gaveta-pressao', ["REGISTRO DE GAVETA", "OU DE PRESSÃO?"], "Os dois ficam na parede. <b>A função é diferente.</b>",
           T('REGISTRO', 'FUNÇÃO', ("Gaveta", "abre ou fecha a passagem"), ("Pressão", "regula a vazão do ponto")),
           'Gaveta no geral, pressão no chuveiro. <b>Trocar gera reclamação.</b>', 'Fonte: catálogos dos fabricantes (Deca, Docol)'),
 '13-12': ('pvc-soldavel-roscavel', ["PVC SOLDÁVEL", "OU ROSCÁVEL?"], "Tubo de água fria tem <b>duas formas de emenda.</b>",
           T('TUBO', 'EMENDA', ("Soldável", "adesivo plástico, junta fixa"), ("Roscável", "veda-rosca, junta desmontável")),
           'Junto do tubo, venda o <b>adesivo ou o veda-rosca certo.</b>', 'Fonte: catálogos dos fabricantes (Tigre, Amanco)'),
 '14-12': ('lixa-80-120-220', ["LIXA 80, 120", "OU 220?"], "Quanto <b>menor o número, mais grossa</b> a lixa.",
           T('GRÃO', 'PARA QUÊ', ("80", "desbastar e tirar tinta velha"), ("120", "preparar a superfície"), ("220", "acabamento entre demãos")),
           'Venda a sequência: <b>do grão grosso ao fino.</b>', 'Fonte: guias técnicos dos fabricantes (Norton, 3M)'),
 '15-12': ('disco-corte-desbaste', ["DISCO DE CORTE", "OU DE DESBASTE?"], "Parecem iguais na prateleira. <b>Não são.</b>",
           T('DISCO', 'USO', ("Corte", "fino, trabalho reto"), ("Desbaste", "grosso, trabalho inclinado")),
           'Disco de corte <b>não aguenta esforço lateral.</b>', 'Fonte: manuais dos fabricantes (Norton, Bosch)'),
 '16-12': ('broca-aco-videa-sds', ["AÇO, VÍDEA", "OU SDS?"], "A broca certa depende <b>do material e da máquina.</b>",
           T('BROCA', 'ONDE USAR', ("Aço rápido", "metal e madeira"), ("Vídea", "alvenaria, com impacto"), ("SDS", "concreto, com martelete")),
           'Pergunte <b>o que vai furar e com qual máquina.</b>', 'Fonte: catálogos dos fabricantes (Bosch, Irwin)'),
 '17-12': ('chuveiro-127-220', ["CHUVEIRO", "127 V OU 220 V?"], "Quem decide é <b>a tensão da casa</b>, não o cliente.",
           T('LIGAÇÃO', 'RESULTADO', ("Tensão igual à da rede", "funciona certo"), ("220 V numa rede 127 V", "aquece pouco"), ("127 V numa rede 220 V", "queima a resistência")),
           'Pergunte a tensão <b>antes de fechar a venda.</b>', 'Fonte: manuais dos fabricantes (Lorenzetti, Fame)'),
 '18-12': ('interruptor-simples-paralelo', ["INTERRUPTOR SIMPLES", "OU PARALELO?"], "Escada e corredor pedem <b>dois pontos de comando.</b>",
           T('INTERRUPTOR', 'FUNÇÃO', ("Simples", "liga de um ponto só"), ("Paralelo", "a mesma lâmpada de dois pontos")),
           'No paralelo, <b>são dois interruptores</b> e fiação própria.', 'Fonte: catálogos dos fabricantes (Tramontina, Schneider)'),
 '19-12': ('tomada-10a-20a', ["TOMADA 10 A", "OU 20 A?"], "A diferença está <b>na grossura do pino.</b>",
           T('TOMADA', 'PINO', ("10 A, uso geral", "4,0 mm"), ("20 A, maior potência", "4,8 mm")),
           'Plugue de 20 A <b>não entra em tomada de 10 A.</b>', 'Fonte: ABNT NBR 14136 · orientações do Idec e do Ibametro'),
 '20-12': ('eletroduto-amarelo-laranja', ["ELETRODUTO AMARELO", "OU LARANJA?"], "A cor indica <b>onde ele pode ir.</b>",
           T('ELETRODUTO', 'ONDE USAR', ("Amarelo (leve)", "embutido na parede"), ("Laranja (reforçado)", "laje e piso")),
           'Laje pede o reforçado: <b>aguenta o peso do concreto.</b>', 'Fonte: catálogos dos fabricantes (Tigre, Amanco)'),
 '21-12': ('fio-rigido-flexivel', ["FIO RÍGIDO OU", "CABO FLEXÍVEL?"], "A bitola segue a mesma regra. <b>O manuseio muda.</b>",
           T('CONDUTOR', 'COMO É', ("Rígido", "um fio só, mais duro"), ("Flexível", "vários fios finos, passa fácil")),
           'Para passar no eletroduto, <b>o flexível facilita.</b>', 'Fonte: catálogos dos fabricantes (Sil, Prysmian)'),
 '22-12': ('valvula-caixa-acoplada', ["VÁLVULA OU", "CAIXA ACOPLADA?"], "A descarga certa depende <b>da água que chega no banheiro.</b>",
           T('DESCARGA', 'PRECISA DE', ("Válvula", "vazão alta e tubulação própria"), ("Caixa acoplada", "funciona com pressão baixa")),
           'Pergunte <b>de onde vem a água</b> antes de indicar.', 'Fonte: catálogos dos fabricantes (Deca, Docol)'),
 '23-12': ('ralo-seco-sifonado', ["RALO SECO", "OU SIFONADO?"], "Um deles <b>segura o cheiro do esgoto.</b>",
           T('RALO', 'COMO FUNCIONA', ("Sifonado", "tem fecho hídrico"), ("Seco", "sem sifão, liga a uma caixa sifonada")),
           'Mau cheiro no banheiro? <b>Comece perguntando pelo ralo.</b>', 'Fonte: fichas técnicas dos fabricantes (Tigre, Amanco)'),
 '24-12': ('fosco-acetinado-brilhante', ["FOSCO, ACETINADO", "OU BRILHANTE?"], "O acabamento muda <b>a limpeza e o visual.</b>",
           T('ACABAMENTO', 'CARACTERÍSTICA', ("Fosco", "disfarça imperfeições"), ("Acetinado", "meio-termo, mais lavável"), ("Brilhante", "mais lavável, realça defeitos")),
           'Parede com defeito? <b>Fosco ajuda a disfarçar.</b>', F_TINTA),
 '25-12': ('fita-isolante-autofusao', ["FITA ISOLANTE OU", "DE AUTOFUSÃO?"], "Emenda em lugar úmido <b>pede as duas.</b>",
           T('FITA', 'FUNÇÃO', ("Isolante (PVC)", "isola a emenda"), ("Autofusão", "funde e veda contra umidade")),
           'Autofusão por baixo, <b>isolante por cima.</b>', 'Fonte: fichas técnicas de fabricantes (3M, Tramontina)'),
 '26-12': ('porcelanato-polido-acetinado', ["PORCELANATO POLIDO", "OU ACETINADO?"], "O brilho bonito <b>pede o lugar certo.</b>",
           T('PORCELANATO', 'ONDE CABE', ("Polido", "área interna e seca"), ("Acetinado", "mais circulação, menos brilho")),
           'Área molhada pede <b>piso próprio, antiderrapante.</b>', 'Fonte: catálogos dos fabricantes (Portobello, Eliane)'),
 '27-12': ('rolo-la-espuma', ["ROLO DE LÃ", "OU DE ESPUMA?"], "Rolo errado <b>estraga tinta boa.</b>",
           T('ROLO', 'PARA QUÊ', ("Lã", "tinta látex e acrílica na parede"), ("Espuma", "esmalte e verniz em superfície lisa")),
           'Junto da tinta, <b>venda o rolo certo.</b>', 'Fonte: guias dos fabricantes de rolos (Atlas, Tigre)'),
 '28-12': ('cola-branca-contato', ["COLA BRANCA OU", "DE CONTATO?"], "Cada cola <b>tem o seu material.</b>",
           T('COLA', 'ONDE USAR', ("Branca (PVA)", "madeira e papel"), ("De contato", "fórmica, borracha, couro")),
           'Cola de contato vai <b>nas duas faces</b> e espera secar ao toque.', 'Fonte: fichas técnicas dos fabricantes (Cascola, Tekbond)'),
 '29-12': ('tinta-piso-parede', ["TINTA DE PISO OU", "DE PAREDE?"], "Chão tem tráfego. <b>Parede não.</b>",
           T('TINTA', 'ONDE USAR', ("Tinta para piso", "garagem, quadra, calçada"), ("Acrílica de parede", "paredes e tetos")),
           'Tinta de parede no chão <b>descasca rápido.</b>', F_TINTA),
}
for d, (n, l, s, tab, nota, fonte) in TEC.items():
    DIAS[d]['s1800'] = (n, tec(l, s, tab, nota, fonte, {'esmalte-agua-solvente': 76, 'registro-gaveta-pressao': 76, 'fosco-acetinado-brilhante': 76}.get(n, 88)), f'Diferença técnica para a loja de material de construção: {" ".join(l).capitalize()} {re.sub("<[^>]+>", "", s)} Dica de produto para o vendedor de balcão')

# ============================================================ FLOW / OBRAS (story 21:00, 21 a 29/12)
FO = {
 '21-12': ('flow-compra-coletiva', flow(["COMPRA COLETIVA", "SEM PERDER O PRAZO"], [("Participar ou não", "A decisão fica registrada."), ("Alerta de vencimento", "Antes de a oferta fechar."), ("Tudo num lugar só", "Sem planilha paralela.")], fs=80),
           'FORTÍS FLOW para loja de material de construção: compra coletiva com decisão registrada e alerta de vencimento'),
 '22-12': ('obras-em-risco', obras(["A OBRA QUE", "ESTÁ EM RISCO"], "O radar separa <b>quente, morna, fria e em risco.</b>", [("Risco à vista", "Antes de o concorrente levar."), ("Quem cuida da obra", "Cada uma com responsável."), ("Ação do dia", "Ligar, visitar, mandar proposta.")], 88),
           'FORTÍS OBRAS para loja de material de construção: radar de obras mostra a obra em risco antes de perder a venda'),
 '23-12': ('flow-agenda-avisos', flow(["A CAMPANHA DE JANEIRO", "JÁ ESTÁ NA AGENDA"], [("Agenda da loja", "Campanhas, eventos e treinamentos."), ("Aviso para todos", "30, 15, 7 e 3 dias antes."), ("Ninguém é pego de surpresa", "Equipe e estoque preparados.")], fs=76),
           'FORTÍS FLOW para loja de material de construção: agenda de campanhas e eventos com aviso para a equipe 30, 15, 7 e 3 dias antes'),
 '24-12': ('obras-evento-janeiro', obras(["O ENCONTRO DE JANEIRO", "JÁ TEM CONTAGEM"], "Evento com profissionais <b>começa a ser lembrado um mês antes.</b>", [("Alertas automáticos", "30, 20, 15, 10, 5 e 1 dia antes."), ("Lista de convidados", "Os profissionais da loja."), ("Nada esquecido", "Do convite ao dia do evento.")], 80),
           'FORTÍS OBRAS para loja de material de construção: evento com profissionais e alertas 30, 20, 15, 10, 5 e 1 dia antes'),
 '25-12': ('flow-preco-etiqueta', flow(["PREÇO ERRADO NA GÔNDOLA", "VIRA AVISO"], [("Vendedor bipa", "E pede a correção na hora."), ("Liderança corrige", "E recebe o alerta."), ("Vendedor é avisado", "Para trocar a etiqueta.")], fs=74),
           'FORTÍS FLOW para loja de material de construção: preço divergente na gôndola vira pedido de correção para a liderança'),
 '26-12': ('obras-profissional-do-ano', obras(["QUEM FOI O PROFISSIONAL", "DO ANO?"], "O ranking mostra <b>quem mais comprou e indicou.</b>", [("Pontos por compra", "Lançados pela liderança."), ("Ranking atualizado", "Sem conta de cabeça."), ("Reconhecimento justo", "Com número, não com palpite.")], 80),
           'FORTÍS OBRAS para loja de material de construção: ranking de profissionais parceiros com pontos para reconhecer o profissional do ano'),
 '27-12': ('flow-devolucao-aprovada', flow(["DEVOLUÇÃO SÓ COM", "O OK DO GERENTE"], [("Aprovação por link", "O gerente decide de onde estiver."), ("Prazo da loja", "Fora dele, bloqueia e mostra o motivo."), ("Ligada à venda", "Tudo registrado, sem papel.")], fs=78),
           'FORTÍS FLOW para loja de material de construção: devolução aprovada pelo gerente por link, com prazo e registro'),
 '28-12': ('obras-morna', obras(["A OBRA MORNA", "É A VENDA DA SEMANA"], "Nem quente, nem perdida: <b>pede contato agora.</b>", [("Status de cada obra", "Quente, morna, fria ou em risco."), ("Fase da obra", "O que ela vai comprar agora."), ("Último contato", "Quem falou e quando.")], 80),
           'FORTÍS OBRAS para loja de material de construção: radar de obras mostra a obra morna que precisa de contato'),
 '29-12': ('flow-balanco-bipado', flow(["BALANÇO", "BIPADO NO CELULAR"], [("Contagem pela câmera", "O vendedor bipa e anota."), ("Balanço rotativo", "Um pedaço da loja por vez."), ("Aprovação da liderança", "Só gerente e dono aprovam.")], fs=84),
           'FORTÍS FLOW para loja de material de construção: balanço de estoque bipado pelo celular, rotativo e aprovado pela liderança'),
}
for d, v in FO.items():
    DIAS[d]['s2100'] = v

# ============================================================ FEED 10:30 (salvável / dica única)
F1030 = {
 '15-12': ('eletrica-do-comodo', [
    capa("MANDE PARA SUA EQUIPE", ["ELÉTRICA DO CÔMODO:", "A LISTA COMPLETA"], "Ele pede o fio. <b>O vendedor completa a lista.</b>", 100),
    slide("PASSAGEM E PROTEÇÃO", ["O QUE VAI", "NA PAREDE"], [("Eletroduto certo", "Amarelo na parede, laranja na laje."), ("Caixas de luz", "Uma para cada ponto."), ("Fio na bitola do circuito", "Conforme o projeto ou o eletricista.")]),
    slide("NO ACABAMENTO", ["O QUE O CLIENTE", "ESQUECE"], [("Tomadas 10 A e 20 A", "Conforme os aparelhos."), ("Interruptores e placas", "Simples ou paralelo."), ("Fita isolante e conectores", "Para as emendas.")], ini=4),
    fim(["E NO QUADRO"], [("Disjuntor do circuito", "Indicado pelo eletricista."), ("Peça para ver o projeto", "Lista certa, cliente seguro.")], 'Quer montar as listas de venda da sua loja? <b>Chame no direct.</b>', 120)],
    'Instalação elétrica na loja de material de construção: a lista completa do cômodo que o cliente não traz.\n\nEletroduto, caixas, fio, tomadas, interruptores, emendas e disjuntor. Salve e mande para sua equipe.\n\nQuer montar as listas de venda da sua loja? Chame no direct.', '#instalacaoeletrica #vendedordebalcao'),
 '16-12': ('produto-isca-margem', [
    capa("PRECIFICAÇÃO NA PRÁTICA", ["NEM TODO PRODUTO", "TEM O MESMO PAPEL"], "Uns trazem o cliente. <b>Outros pagam a conta.</b>", 96),
    slide("O PAPEL DE CADA UM", ["TRÊS TIPOS", "DE PRODUTO"], [("Produto de atração", "Cimento, areia: o cliente compara."), ("Produto de giro", "Sai todo dia, margem moderada."), ("Produto de margem", "Acabamento, ferramenta, acessório.")]),
    slide("NA HORA DE PRECIFICAR", ["O QUE MUDA"], [("Atração com preço justo", "Ele traz o cliente para a loja."), ("Margem bem trabalhada", "É onde a loja ganha."), ("Venda casada", "Quem levou o cimento leva o resto.")], ini=4),
    fim(["CUIDADO"], [("Não dê desconto no de margem", "Para compensar o de atração."), ("Revise a lista todo mês", "Preço de mercado muda.")], 'Quer revisar a precificação da sua loja? <b>Chame no direct.</b>', 120)],
    'Precificação na loja de material de construção: nem todo produto tem o mesmo papel.\n\nProduto de atração, de giro e de margem pedem preços diferentes. Salve e mande para quem forma preço na sua loja.\n\nQuer revisar a precificação? Chame no direct.', '#precificacao #margemdelucro'),
 '17-12': ('lista-drywall', [
    capa("MANDE PARA SUA EQUIPE", ["DRYWALL:", "A LISTA INTEIRA"], "A chapa é só o começo. <b>A parede precisa de tudo isto.</b>", 112),
    slide("ESTRUTURA", ["O ESQUELETO", "DA PAREDE"], [("Guias", "Fixadas no piso e no teto."), ("Montantes", "Na distância do projeto."), ("Parafusos e buchas", "Do tipo certo para cada fixação.")]),
    slide("FECHAMENTO", ["O QUE FECHA", "E ACABA"], [("Chapa certa", "ST, RU ou RF, conforme o ambiente."), ("Fita e massa de rejunte", "Para as juntas não trincarem."), ("Cantoneira", "Protege as quinas.")], ini=4),
    fim(["NÃO ESQUEÇA"], [("Lã mineral", "Se o cliente quer isolamento acústico."), ("Reforço para peso", "Pia, TV, armário: prever antes.")], 'Quer montar as listas de venda da sua loja? <b>Chame no direct.</b>', 120)],
    'Drywall na loja de material de construção: a lista inteira, da guia à massa de rejunte.\n\nEstrutura, chapa certa, fita, massa, cantoneira e reforço para peso. Salve e mande para sua equipe.\n\nQuer montar as listas de venda da sua loja? Chame no direct.', '#drywall #vendedordebalcao'),
 '19-12': ('reforma-perguntas-contador', unico("REFORMA TRIBUTÁRIA", ["4 PERGUNTAS PARA", "O SEU CONTADOR"], "A reforma muda a forma de calcular imposto. <b>Leve estas perguntas na próxima reunião.</b>",
    [("Meu regime continua o melhor?", "Com as regras novas de crédito."), ("Meus cadastros estão certos?", "NCM e dados de cada produto."), ("Meus fornecedores geram crédito?", "Isso pesa na hora de comprar."), ("O que muda no meu preço?", "Antes de mexer na tabela.")],
    'Quer organizar a loja para a reforma? <b>Chame no direct.</b>', 68),
    'Reforma tributária na loja de material de construção: quatro perguntas para levar ao seu contador.\n\nRegime, cadastro dos produtos, crédito nas compras e preço de venda. Cada loja deve validar as decisões com o seu contador.\n\nQuer organizar a loja para a reforma? Chame no direct.', '#reformatributaria #contabilidade'),
 '20-12': ('arquiteto-cliente', unico("MANDE PARA SUA EQUIPE", ["O ARQUITETO TAMBÉM", "É CLIENTE"], "Ele não compra no balcão: <b>ele decide o que a obra compra.</b>",
    [("Catálogo e amostra à mão", "Ele escolhe com o cliente dele."), ("Ficha técnica rápida", "Ele precisa especificar certo."), ("Prazo confirmado", "A obra dele tem cronograma."), ("Um contato fixo na loja", "Que responde no mesmo dia.")],
    'Quer atender melhor quem especifica? <b>Chame no direct.</b>', 78),
    'Arquiteto na loja de material de construção: ele não compra no balcão, mas decide o que a obra vai comprar.\n\nAmostra, ficha técnica, prazo confirmado e um contato fixo. Salve e mande para sua equipe.\n\nQuer atender melhor quem especifica? Chame no direct.', '#arquitetura #vendas'),
 '21-12': ('venda-no-caixa', [
    capa("MANDE PARA SUA EQUIPE", ["O CAIXA TAMBÉM", "VENDE"], "Enquanto o cliente espera, <b>o item certo está ao alcance da mão.</b>", 112),
    slide("PERTO DO CAIXA", ["ITENS DE", "LEMBRANÇA"], [("Fita isolante e veda-rosca", "Todo mundo precisa e esquece."), ("Pilha e lâmpada", "Compra rápida, sem pensar."), ("Abraçadeira e parafuso avulso", "O que falta para terminar o serviço.")]),
    slide("COMO EXPOR", ["SIMPLES E", "VISÍVEL"], [("Preço grande", "O cliente não pergunta."), ("Reposição diária", "Gancheira vazia não vende."), ("Troca por estação", "Dezembro pede itens de presente.")], ini=4),
    fim(["E O CAIXA"], [("Uma frase pronta", "\"Precisa de fita ou veda-rosca?\""), ("Sem empurrar", "Lembrar é ajudar o cliente.")], 'Quer deixar a frente de caixa mais vendedora? <b>Chame no direct.</b>', 120)],
    'Frente de caixa na loja de material de construção: o caixa também vende.\n\nItens de lembrança, preço visível, reposição diária e uma frase pronta. Salve e mande para sua equipe.\n\nQuer deixar o caixa mais vendedor? Chame no direct.', '#visualmerchandising #vendas'),
 '22-12': ('lista-pia-cozinha', [
    capa("MANDE PARA SUA EQUIPE", ["PIA DE COZINHA:", "O QUE FALTA NA LISTA"], "A cuba ele já escolheu. <b>A instalação inteira é com o vendedor.</b>", 100),
    slide("ÁGUA QUE CHEGA", ["ABASTECIMENTO"], [("Torneira ou misturador", "Conforme o ponto de água."), ("Engate flexível", "Na medida da ligação."), ("Registro do ponto", "Para manutenção sem fechar a casa.")]),
    slide("ÁGUA QUE SAI", ["ESGOTO"], [("Válvula da cuba", "Do tamanho certo da cuba."), ("Sifão", "Segura o cheiro do esgoto."), ("Veda-rosca e silicone", "Para vedar sem vazamento.")], ini=4),
    fim(["PERGUNTE"], [("Tem filtro ou purificador?", "Pede ponto e conexão a mais."), ("A bancada é de pedra?", "Silicone neutro.")], 'Quer montar as listas de venda da sua loja? <b>Chame no direct.</b>', 120)],
    'Pia de cozinha na loja de material de construção: o que falta na lista do cliente.\n\nTorneira, engate, registro, válvula, sifão e vedação certa. Salve e mande para sua equipe.\n\nQuer montar as listas de venda da sua loja? Chame no direct.', '#hidraulica #vendedordebalcao'),
 '23-12': ('lista-calcada-garagem', [
    capa("MANDE PARA SUA EQUIPE", ["CALÇADA E GARAGEM:", "A LISTA DO CONCRETO"], "Cimento, areia e brita todo mundo lembra. <b>O resto faz o piso durar.</b>", 96),
    slide("A BASE", ["ANTES DO", "CONCRETO"], [("Base compactada", "Brita ou material indicado."), ("Lona plástica", "Para o concreto não perder água."), ("Tela soldada", "Quando o piso recebe carro.")]),
    slide("O CONCRETO", ["NA HORA", "DE FAZER"], [("Cimento, areia e brita", "No traço do responsável pela obra."), ("Juntas", "Para o piso não trincar à toa."), ("Cura", "Molhar nos primeiros dias.")], ini=4),
    fim(["ACABAMENTO"], [("Tinta de piso", "Se o cliente quer cor."), ("Caimento para a água", "Planejado antes de concretar.")], 'Quer montar as listas de venda da sua loja? <b>Chame no direct.</b>', 120)],
    'Calçada e garagem na loja de material de construção: a lista do concreto que faz o piso durar.\n\nBase, lona, tela, traço, juntas, cura e acabamento. Salve e mande para sua equipe.\n\nQuer montar as listas de venda da sua loja? Chame no direct.', '#concreto #vendedordebalcao'),
 '24-12': ('antes-do-recesso', unico("VÉSPERA DE NATAL", ["ANTES DE FECHAR", "PARA O NATAL"], "Cinco minutos de cuidado <b>evitam dor de cabeça na volta.</b>",
    [("Entregas avisadas", "Cliente sabe o dia certo."), ("Horário especial divulgado", "Na porta, no Google e no Instagram."), ("Caixa fechado e conferido", "Antes de a equipe sair."), ("Alarme e portas conferidos", "Loja segura no feriado.")],
    'Boas festas para você <b>e para toda a sua equipe.</b>', 80),
    'Véspera de Natal na loja de material de construção: quatro cuidados antes de fechar para o feriado.\n\nEntregas avisadas, horário divulgado, caixa conferido e loja segura. Boas festas para você e sua equipe.\n\nConte com a Fortís em 2027: é só chamar no direct.', '#natal #gestaodeloja'),
 '25-12': ('feliz-natal', unico("FELIZ NATAL", ["OBRIGADO POR", "MAIS UM ANO"], "Cada loja aberta <b>ajuda alguém a construir um sonho.</b>",
    [("Para quem abriu a porta cedo", "Todos os dias do ano."), ("Para a equipe do balcão", "E do depósito."), ("Para os profissionais parceiros", "Que confiaram na loja."), ("Para as famílias", "Que esperaram em casa.")],
    'Feliz Natal da <b>FORTÍS SOLUÇÕES MATCON.</b>', 90),
    'Feliz Natal para cada loja de material de construção do Brasil.\n\nObrigado a quem abriu a porta todos os dias, à equipe, aos profissionais parceiros e às famílias que esperaram em casa.\n\nFeliz Natal da FORTÍS SOLUÇÕES MATCON. Se quiser conversar, o direct está aberto.', '#natal #feliznatal'),
 '26-12': ('troca-de-presente', [
    capa("MANDE PARA SUA EQUIPE", ["TROCA DE", "PRESENTE"], "O cliente que vem trocar <b>pode sair comprando mais.</b>", 120),
    slide("NO BALCÃO", ["COMO ATENDER"], [("Receba com simpatia", "Troca não é problema, é visita."), ("Siga a regra da loja", "Prazo e condição iguais para todos."), ("Confira o produto", "Embalagem e estado, sem constranger.")]),
    fim(["APROVEITE"], [("Mostre a opção certa", "O que ele precisava de verdade."), ("Complete a compra", "O acessório que faltava.")], 'Quer uma política de troca clara na sua loja? <b>Chame no direct.</b>', 120)],
    'Troca de presente na loja de material de construção: o cliente que vem trocar pode sair comprando mais.\n\nSimpatia, regra igual para todos, conferência sem constrangimento e a opção certa. Salve e mande para sua equipe.\n\nQuer uma política de troca clara? Chame no direct.', '#atendimento #vendas'),
 '27-12': ('primeira-reuniao-2027', unico("MANDE PARA SEU GERENTE", ["A PRIMEIRA", "REUNIÃO DE 2027"], "Meia hora no primeiro dia útil <b>dá o tom do ano.</b>",
    [("O que deu certo em 2026", "Comece reconhecendo."), ("A meta de janeiro", "Um número que todos entendem."), ("Uma mudança só", "A mais importante para o ano."), ("Quem cuida do quê", "Cada um sai sabendo a sua parte.")],
    'Quer ajuda para planejar 2027? <b>Chame no direct.</b>', 96),
    'Reunião de equipe na loja de material de construção: a primeira reunião de 2027 em quatro pontos.\n\nReconhecer, meta de janeiro, uma mudança e quem cuida do quê. Salve e mande para o seu gerente.\n\nQuer ajuda para planejar 2027? Chame no direct.', '#lideranca #gestaodeequipe'),
 '28-12': ('balanco-de-fim-de-ano', [
    capa("MANDE PARA SUA EQUIPE", ["BALANÇO DE ESTOQUE", "SEM BAGUNÇA"], "Contar é fácil. <b>Contar certo pede roteiro.</b>", 100),
    slide("ANTES DE CONTAR", ["PREPARE"], [("Data e horário definidos", "Com a loja parada ou fechada."), ("Notas lançadas", "Entradas e saídas em dia."), ("Mapa por setor", "Cada dupla com a sua área.")]),
    slide("NA CONTAGEM", ["CONTE CERTO"], [("Duas pessoas por área", "Uma conta, outra confere."), ("Unidade certa", "Caixa, peça, metro, saco."), ("Diferença recontada", "Antes de lançar no sistema.")], ini=4),
    fim(["DEPOIS"], [("Explique as diferenças", "Perda, erro de lançamento ou furto."), ("Ajuste o processo", "Para não repetir no próximo.")], 'Quer organizar o balanço da sua loja? <b>Chame no direct.</b>', 120)],
    'Balanço de estoque na loja de material de construção: o roteiro para contar certo no fim do ano.\n\nPreparar, contar em dupla, recontar a diferença e ajustar o processo. Salve e mande para sua equipe.\n\nQuer organizar o balanço? Chame no direct.', '#gestaodeestoque #inventario'),
 '29-12': ('plano-2027-uma-folha', [
    capa("PLANEJAMENTO", ["O PLANO DE 2027", "CABE EM UMA FOLHA"], "Plano grande demais <b>fica na gaveta.</b> Comece por estas quatro linhas.", 100),
    slide("NA FOLHA", ["AS QUATRO", "LINHAS"], [("Quanto vender", "Por mês, não só no ano."), ("Qual margem", "A média que a loja precisa."), ("Qual mudança", "Uma só, a mais importante.")]),
    fim(["E A QUARTA"], [("Quem cuida de cada linha", "Nome, não setor."), ("Revisão todo mês", "Na mesma data, com a equipe.")], 'Quer montar o plano de 2027 da sua loja? <b>Chame no direct.</b>', 120)],
    'Planejamento da loja de material de construção: o plano de 2027 cabe em uma folha.\n\nQuanto vender, qual margem, qual mudança e quem cuida de cada linha. Salve e mande para o seu sócio ou gerente.\n\nQuer montar o plano de 2027? Chame no direct.', '#planejamento #donodeloja'),
}
for d, v in F1030.items():
    DIAS[d]['f1030'] = v

# ============================================================ A CONTA DA LOJA (feed 15:30, 21 a 29/12)
F1530 = {
 '21-12': ('conta-lampada-led', conta(["40 LÂMPADAS", "TROCADAS POR LED"], "Loja aberta <b>12 horas por dia, 26 dias</b> no mês.",
    [("40 lâmpadas: de 40 W para 18 W", "−880 W"), ("Horas acesas no mês", "312 h"), ("Energia economizada", "275 kWh"), ("A R$ 0,90 por kWh", "R$ 247/mês")], (3,),
    'Quase R$ 3 mil por ano. <b>Quer achar outras economias? Chame no direct.</b>', 88),
    'Conta de energia na loja de material de construção: trocar 40 lâmpadas por LED economiza R$ 247 por mês.\n\nQuase R$ 3 mil por ano. Exemplo ilustrativo: a tarifa e o horário mudam de loja para loja.\n\nQuer achar outras economias? Chame no direct.', '#economiadeenergia #custos'),
 '22-12': ('conta-espaco-parado', conta(["MERCADORIA ENCALHADA", "TAMBÉM PAGA ALUGUEL"], "Aluguel de <b>R$ 6.000</b> por um depósito de <b>400 m²</b>.",
    [("Custo do m² por mês", "R$ 15"), ("Área ocupada com encalhe", "40 m²"), ("Custo do espaço parado no mês", "R$ 600"), ("Em 12 meses", "R$ 7.200")], (3,),
    'Espaço também é dinheiro. <b>Quer liberar o seu? Chame no direct.</b>', 74),
    'Estoque parado na loja de material de construção: mercadoria encalhada também paga aluguel.\n\n40 m² parados custam R$ 600 por mês, R$ 7.200 no ano. Exemplo ilustrativo.\n\nQuer liberar espaço na sua loja? Chame no direct.', '#gestaodeestoque #custos'),
 '23-12': ('conta-hora-do-dono', conta(["QUANTO VALE UMA", "HORA DO DONO?"], "Loja com <b>lucro de R$ 26.000</b> e dono trabalhando <b>260 horas</b> no mês.",
    [("Cada hora do dono vale", "R$ 100"), ("Descarregar caminhão (2 h/semana)", "8 h/mês"), ("Custo em tempo do dono", "R$ 800/mês")], (2,),
    'Seu tempo vale mais na gestão. <b>Quer delegar melhor? Chame no direct.</b>', 88),
    'Tempo do dono na loja de material de construção: quanto vale uma hora sua?\n\nCom R$ 26.000 de lucro em 260 horas, cada hora vale R$ 100. Duas horas por semana no caminhão custam R$ 800 por mês. Exemplo ilustrativo.\n\nQuer delegar melhor? Chame no direct.', '#gestaodotempo #donodeloja'),
 '24-12': ('conta-cheque-especial', conta(["O CHEQUE ESPECIAL", "QUE VIROU SÓCIO"], "A loja usa <b>R$ 20.000</b> do limite o mês inteiro.",
    [("Limite usado", "R$ 20.000"), ("Juros de 8% ao mês", "R$ 1.600"), ("Em 12 meses, sem juros sobre juros", "R$ 19.200")], (2,),
    'Capital de giro planejado custa menos. <b>Chame no direct.</b>', 88),
    'Capital de giro na loja de material de construção: o cheque especial que virou sócio.\n\nR$ 20.000 usados o mês todo a 8% ao mês custam R$ 1.600 por mês, R$ 19.200 no ano. Exemplo ilustrativo: confira a taxa real com o seu banco.\n\nQuer planejar o caixa? Chame no direct.', '#capitaldegiro #fluxodecaixa'),
 '25-12': ('conta-de-natal', conta(["A CONTA QUE NÃO", "CABE NA PLANILHA"], "Hoje a conta da loja <b>é outra.</b>",
    [("Dias de porta aberta em 2026", "mais de 300"), ("Pessoas na equipe", "cada uma conta"), ("Famílias que dependem da loja", "todas"), ("Um Natal em casa", "não tem preço")], (3,),
    'Feliz Natal, lojista. <b>Hoje, a loja é a sua família.</b>', 88),
    'Natal na loja de material de construção: a conta que não cabe na planilha.\n\nMais de 300 dias de porta aberta, uma equipe inteira e as famílias que dependem da loja. Hoje, a conta é outra.\n\nFeliz Natal da FORTÍS SOLUÇÕES MATCON.', '#natal #gratidao'),
 '26-12': ('conta-rota-sem-plano', conta(["30 KM A MAIS", "TODO DIA"], "Caminhão de entrega <b>sem rota planejada</b>, rodando 26 dias no mês.",
    [("Quilômetros a mais no mês", "780 km"), ("Consumo de 5 km por litro", "156 litros"), ("A R$ 6,20 o litro de diesel", "R$ 967/mês")], (2,),
    'Rota planejada economiza combustível e tempo. <b>Chame no direct.</b>', 92),
    'Entrega na loja de material de construção: 30 km a mais por dia custam quase R$ 1.000 de diesel por mês.\n\n780 km no mês, 156 litros, R$ 967. Exemplo ilustrativo: o preço do diesel e o consumo mudam de loja para loja.\n\nQuer planejar as rotas de entrega? Chame no direct.', '#logistica #entrega'),
 '27-12': ('conta-preco-velho', conta(["PREÇO VELHO", "NA GÔNDOLA"], "Etiqueta de <b>R$ 89,90</b> num produto que já custa <b>R$ 99,90.</b>",
    [("Diferença por venda", "R$ 10"), ("30 vendas no mês", "R$ 300"), ("Em 12 meses", "R$ 3.600")], (2,),
    'Na dúvida, vale o menor preço para o cliente. <b>Chame no direct.</b>', 96),
    'Preço na gôndola da loja de material de construção: a etiqueta velha que custa R$ 3.600 por ano.\n\nR$ 10 de diferença em 30 vendas por mês. E quando o preço exposto é menor, é ele que vale para o cliente. Exemplo ilustrativo.\n\nQuer organizar preço e etiqueta? Chame no direct.', '#precificacao #etiqueta'),
 '28-12': ('conta-furo-de-estoque', conta(["1% DE FURO", "NO ESTOQUE"], "Estoque de <b>R$ 400.000</b> e diferença de 1% no balanço.",
    [("Mercadoria que sumiu", "R$ 4.000"), ("Margem bruta média", "25%"), ("Venda para repor esse lucro", "R$ 16.000")], (2,),
    'Balanço bem feito mostra onde está o furo. <b>Chame no direct.</b>', 96),
    'Furo de estoque na loja de material de construção: 1% de diferença no balanço pede R$ 16.000 de venda para repor.\n\nEstoque de R$ 400.000, R$ 4.000 sumidos e margem de 25%. Exemplo ilustrativo.\n\nQuer achar o furo do seu estoque? Chame no direct.', '#gestaodeestoque #inventario'),
 '29-12': ('conta-meta-2027', conta(["CRESCER 10%", "EM 2027"], "Loja que vendeu <b>R$ 1,8 milhão</b> em 2026.",
    [("10% a mais no ano", "R$ 180.000"), ("Por mês", "R$ 15.000"), ("Por dia (26 dias no mês)", "R$ 577")], (2,),
    'Meta grande fica pequena por dia. <b>Quer montar a sua? Chame no direct.</b>', 96),
    'Meta de vendas da loja de material de construção: crescer 10% em 2027 são R$ 577 a mais por dia.\n\nDe R$ 1,8 milhão para R$ 1,98 milhão: R$ 15.000 por mês, R$ 577 por dia de loja aberta. Exemplo ilustrativo.\n\nQuer montar a meta da sua loja? Chame no direct.', '#metas #planejamento'),
}
for d, v in F1530.items():
    DIAS[d]['f1530'] = v

# ============================================================ ESPELHO DO DONO (feed 19:30, 15 a 29/12)
F1930 = {
 '15-12': ('espelho-melhor-vendedor', ["VOCÊ É O MELHOR", "VENDEDOR DA LOJA"], [("O cliente grande só quer você", "E você atende."), ("A equipe espera você fechar", "Os pedidos difíceis."), ("Quando você sai", "A venda cai."), ("E a gestão fica", "Para depois do expediente.")], 'Vender bem é ótimo. Só você vender é risco.',
    'Dono de loja de material de construção que é o melhor vendedor: quando só você vende, a loja para quando você sai.\n\nSe você se viu aqui, chame no direct.', '#vendas #donodeloja'),
 '16-12': ('espelho-quanto-vendeu-ontem', ["VOCÊ SABE QUANTO", "VENDEU ONTEM?"], [("Precisa pedir para alguém", "Puxar o relatório."), ("O número chega dias depois", "Quando já não dá para agir."), ("A margem do dia", "Ninguém sabe."), ("E a decisão de hoje", "Sai no palpite.")], 'Número na hora certa muda a decisão.',
    'Gestão da loja de material de construção: você sabe quanto vendeu ontem sem pedir para ninguém?\n\nSe a resposta demorou, chame no direct.', '#indicadores #donodeloja'),
 '17-12': ('espelho-estoque-sistema', ["ESTÁ NO SISTEMA,", "MAS NÃO NA PRATELEIRA"], [("O sistema diz que tem 20", "A prateleira tem 3."), ("O vendedor promete", "E depois liga desmarcando."), ("A compra é feita", "Em cima de número errado."), ("E ninguém sabe", "Onde a diferença começou.")], 'Estoque que não bate é dinheiro sem dono.',
    'Estoque da loja de material de construção: quando está no sistema, mas não está na prateleira.\n\nSe você se viu aqui, chame no direct.', '#gestaodeestoque #donodeloja'),
 '18-12': ('espelho-reuniao-nunca-acontece', ["A REUNIÃO QUE", "NUNCA ACONTECE"], [("Marcada para segunda", "Adiada por causa do movimento."), ("Remarcada para sexta", "Adiada por causa da entrega."), ("Os recados vão por áudio", "E cada um entende de um jeito."), ("O problema de outubro", "Ainda está lá.")], 'Equipe alinhada precisa de hora marcada.',
    'Gestão de equipe na loja de material de construção: a reunião que nunca acontece.\n\nSe você se viu aqui, chame no direct.', '#gestaodeequipe #lideranca'),
 '19-12': ('espelho-desconto-para-nao-discutir', ["O DESCONTO PARA", "NÃO DISCUTIR"], [("O cliente insiste", "E você cede para acabar logo."), ("O vendedor vê", "E aprende a fazer igual."), ("A margem do mês", "Vai embora em pequenos pedaços."), ("E ninguém sabe", "Quanto foi no total.")], 'Desconto sem regra vira hábito na equipe.',
    'Desconto na loja de material de construção: quando o dono dá desconto só para não discutir.\n\nSe você se viu aqui, chame no direct.', '#negociacao #margemdelucro'),
 '20-12': ('espelho-cliente-sumiu', ["O MELHOR CLIENTE SUMIU", "E NINGUÉM PERCEBEU"], [("Comprava todo mês", "Parou em setembro."), ("Ninguém ligou", "Porque ninguém viu."), ("Hoje ele compra", "No concorrente da avenida."), ("E você descobre", "Por acaso, na rua.")], 'Cliente bom precisa ser acompanhado.',
    'Relacionamento com o cliente na loja de material de construção: o melhor cliente sumiu e ninguém percebeu.\n\nSe você se viu aqui, chame no direct.', '#relacionamento #fidelizacao'),
 '21-12': ('espelho-profissional-concorrente', ["O PEDREIRO COMPRA", "NO CONCORRENTE"], [("Ele conhece sua loja", "Mas o cliente dele vai no outro."), ("Lá chamam pelo nome", "E resolvem rápido."), ("Aqui ele espera na fila", "Como qualquer um."), ("E leva junto", "Cada obra que indica.")], 'Profissional bem tratado traz a obra inteira.',
    'Profissional da obra na loja de material de construção: quando o pedreiro leva os clientes para o concorrente.\n\nSe você se viu aqui, chame no direct.', '#pedreiro #relacionamento'),
 '22-12': ('espelho-papelada-domingo', ["A PAPELADA ESPERA", "O DOMINGO"], [("Durante a semana", "Só balcão e telefone."), ("Boleto, nota e conferência", "Ficam para o fim de semana."), ("A família espera", "Você terminar."), ("E segunda começa", "Com você já cansado.")], 'Rotina administrativa precisa de horário na semana.',
    'Rotina do dono de loja de material de construção: quando a papelada fica para o domingo.\n\nSe você se viu aqui, chame no direct.', '#rotina #donodeloja'),
 '23-12': ('espelho-problema-pelo-cliente', ["VOCÊ SABE DO PROBLEMA", "PELO CLIENTE"], [("A entrega atrasou", "E ninguém avisou você."), ("O produto chegou errado", "E o cliente ligou primeiro."), ("A reclamação veio", "Pelo Google."), ("E a equipe sabia", "Desde ontem.")], 'Informação tem que chegar ao dono antes do cliente.',
    'Comunicação interna na loja de material de construção: quando o dono descobre o problema pelo cliente.\n\nSe você se viu aqui, chame no direct.', '#comunicacao #gestaodeloja'),
 '24-12': ('espelho-mes-fecha-dia-10', ["O MÊS SÓ FECHA", "NO DIA 10"], [("Dezembro acabou", "E o resultado ainda não saiu."), ("Lançamento atrasado", "Nota que ninguém achou."), ("Quando o número chega", "Janeiro já está correndo."), ("E a decisão", "Fica para fevereiro.")], 'Fechamento rápido é decisão rápida.',
    'Fechamento do mês na loja de material de construção: quando o resultado só sai no dia 10.\n\nSe você se viu aqui, chame no direct.', '#gestaofinanceira #indicadores'),
 '25-12': ('espelho-natal-em-casa', ["O ANO TODO NA LOJA.", "HOJE, EM CASA."], [("Celular longe", "A loja está fechada."), ("Mesa cheia", "Com quem esperou o ano todo."), ("Conversa sem pressa", "Sem olhar o relógio."), ("Amanhã a loja volta", "Hoje é dia de família.")], 'Feliz Natal, lojista.',
    'Natal do dono de loja de material de construção: o ano todo na loja, hoje em casa.\n\nCelular longe e mesa cheia. Feliz Natal da FORTÍS SOLUÇÕES MATCON.', '#natal #familia'),
 '26-12': ('espelho-representante-liga', ["O REPRESENTANTE LIGA", "E VOCÊ NÃO SABE"], [("\"Precisa de cimento?\"", "Você não sabe dizer."), ("Pede por garantia", "E o estoque enche."), ("Ou não pede", "E falta no sábado."), ("A compra decide você", "Em vez do contrário.")], 'Compra boa começa no número do estoque.',
    'Compras na loja de material de construção: quando o representante liga e você não sabe se precisa.\n\nSe você se viu aqui, chame no direct.', '#compras #gestaodeestoque'),
 '27-12': ('espelho-treinamento-depois', ["O TREINAMENTO", "FICA PARA DEPOIS"], [("Vendedor novo aprende", "Olhando o colega."), ("Produto novo chega", "E ninguém sabe explicar."), ("O erro se repete", "E a culpa é da pessoa."), ("E o depois", "Nunca chega.")], 'Equipe treinada vende mais e erra menos.',
    'Treinamento na loja de material de construção: quando ensinar a equipe sempre fica para depois.\n\nSe você se viu aqui, chame no direct.', '#treinamento #gestaodeequipe'),
 '28-12': ('espelho-promete-nao-cumpre', ["A LOJA PROMETE", "O QUE NÃO CUMPRE"], [("Entrega para amanhã", "Prometida às 18h."), ("O caminhão já está cheio", "E ninguém olhou."), ("O cliente espera", "E liga três vezes."), ("A confiança", "Vai embora com ele.")], 'Promessa boa é a que a operação consegue cumprir.',
    'Entrega na loja de material de construção: quando a loja promete o que não consegue cumprir.\n\nSe você se viu aqui, chame no direct.', '#logistica #atendimento'),
 '29-12': ('espelho-2026-seria-diferente', ["VOCÊ PROMETEU QUE", "2026 SERIA DIFERENTE"], [("Mais tempo para a gestão", "Ficou no papel."), ("Equipe mais independente", "Ainda liga para você."), ("Números na mão", "Continuam atrasados."), ("E 2027 já começa", "Daqui a dois dias.")], 'Promessa de ano novo precisa de plano.',
    'Planejamento do dono de loja de material de construção: você prometeu que 2026 seria diferente?\n\nSe ficou no papel, chame no direct.', '#planejamento #donodeloja'),
}
for d, (n, l, it, cta, leg, tg) in F1930.items():
    DIAS[d]['f1930'] = (n, espelho(l, it, cta, 92), leg, tg)

# ============================================================ TODA LOJA PRECISA TER (feed 22:30, 21 a 29/12)
F2230 = {
 '21-12': ('toda-loja-fornecedor-reserva', ["UM FORNECEDOR", "RESERVA"], "Quando o principal atrasa, <b>a loja não pode parar.</b>",
    [("Para os itens que mais vendem", "Cimento, areia, tubo, fio."), ("Cadastro pronto", "Antes de precisar."), ("Compra de vez em quando", "Para manter a porta aberta."), ("Preço acompanhado", "Para comparar de verdade.")], '#compras #fornecedores'),
 '22-12': ('toda-loja-calendario-2027', ["O CALENDÁRIO", "DE 2027 PRONTO"], "Campanha boa <b>começa a ser preparada um mês antes.</b>",
    [("Datas fortes do ano", "Dia das Mães, Dia dos Pais, Natal."), ("Épocas de obra", "Chuva, seca, férias."), ("Treinamentos marcados", "Antes das campanhas."), ("Compras planejadas", "Para cada data.")], '#planejamento #marketing'),
 '23-12': ('toda-loja-reserva-de-caixa', ["UMA RESERVA", "DE CAIXA"], "Mês fraco acontece. <b>Sem reserva, vira dívida.</b>",
    [("Um valor separado", "Fora do caixa do dia a dia."), ("Meta de meses cobertos", "De custos fixos."), ("Regra para usar", "Só em emergência."), ("Reposição combinada", "Quando o mês for bom.")], '#fluxodecaixa #gestaofinanceira'),
 '24-12': ('toda-loja-horario-de-festas', ["HORÁRIO DE FESTAS", "BEM DIVULGADO"], "Cliente que encontra a porta fechada <b>vai para outra loja.</b>",
    [("Placa na porta", "Com antecedência."), ("Google atualizado", "Horário especial dos feriados."), ("Instagram e WhatsApp", "Com a mesma informação."), ("Entregas reprogramadas", "E clientes avisados.")], '#natal #atendimento'),
 '25-12': ('toda-loja-gratidao-equipe', ["UM MOMENTO DE", "GRATIDÃO COM A EQUIPE"], "Ninguém faz uma loja <b>sozinho.</b>",
    [("Um encontro de fim de ano", "Simples e com todos."), ("Um obrigado para cada um", "Pelo nome."), ("As vitórias de 2026", "Lembradas juntas."), ("A família por perto", "Quando der.")], '#natal #equipe'),
 '26-12': ('toda-loja-documentos-em-dia', ["DOCUMENTOS DA LOJA", "COM VENCIMENTO NA AGENDA"], "Alvará vencido <b>vira problema na pior hora.</b>",
    [("Alvará e licenças", "Com a data de renovação."), ("Vistoria dos bombeiros", "Em dia, com o extintor conferido."), ("Contratos e seguros", "Na mesma pasta."), ("Um responsável", "Que avisa antes de vencer.")], '#gestaodeloja #organizacao'),
 '27-12': ('toda-loja-seguro', ["SEGURO DA LOJA", "E DO ESTOQUE"], "Incêndio, alagamento e roubo <b>não avisam antes.</b>",
    [("Valor do estoque atualizado", "Para a cobertura acompanhar."), ("Coberturas conferidas", "Com o corretor."), ("Vencimento na agenda", "Para não ficar descoberto."), ("Documentos guardados", "Notas e inventário.")], '#seguro #gestaodeloja'),
 '28-12': ('toda-loja-funcao-escrita', ["CADA FUNÇÃO", "ESCRITA"], "Se ninguém sabe o que é seu, <b>tudo volta para o dono.</b>",
    [("O que cada cargo faz", "Em poucas linhas."), ("O que decide sozinho", "E o que pede autorização."), ("A quem responde", "Sem dúvida."), ("Como é avaliado", "Com número, não com impressão.")], '#gestaodeequipe #organizacao'),
 '29-12': ('toda-loja-plano-de-treinamento', ["UM PLANO DE", "TREINAMENTO PARA 2027"], "Treinar uma vez por ano <b>não muda a equipe.</b>",
    [("Um tema por mês", "Produto, atendimento, processo."), ("Data marcada", "Na agenda da loja."), ("Quem ensina", "Fornecedor, gerente ou consultor."), ("O que mudou depois", "Medido no balcão.")], '#treinamento #gestaodeequipe'),
}
for d, (n, l, s, it, tg) in F2230.items():
    tl = " ".join(l).capitalize()
    DIAS[d]['f2230'] = (n, toda(l, s, it, 88), f'Toda loja de material de construção precisa ter: {tl.lower()}.\n\n{re.sub("<[^>]+>", "", s)} Sua loja já tem? Diagnóstico sem custo no direct.', tg)


# ============================================================ montagem
FEEDS = (('f1030', '1030'), ('f1530', '1530'), ('f1930', '1930'), ('f2230', '2230'))
STORIES = (('s0600', '0600'), ('s1800', '1800'), ('s2100', '2100'))


def montar(dias):
    itens, meta = [], []
    for d in dias:
        c = DIAS[d]
        pasta = os.path.join(G.RAIZ, 'posts', '2026-12', 'dia-' + d)
        for chave, hora in FEEDS:
            if chave not in c: continue
            nome, arte, leg, tags = c[chave]
            if isinstance(arte, list):
                arqs = [f'{hora}-{nome}-{i + 1}' for i in range(len(arte))]
                for a, h in zip(arqs, arte): itens.append((pasta, a, h, (W, H)))
            else:
                arqs = [f'{hora}-{nome}']; itens.append((pasta, arqs[0], arte, (W, H)))
            meta.append(dict(dia=d, hora=hora, tipo='POST', arquivos=[os.path.relpath(os.path.join(pasta, a + '.jpg'), G.RAIZ) for a in arqs], legenda=leg + '\n\n' + HT + ' ' + tags, titulo=nome))
        for chave, hora in STORIES:
            if chave not in c: continue
            nome, arte, alt = c[chave]
            a = f'story-{hora}-{nome}'; itens.append((pasta, a, arte, (SW, SH)))
            meta.append(dict(dia=d, hora=hora, tipo='STORY', arquivos=[os.path.relpath(os.path.join(pasta, a + '.jpg'), G.RAIZ)], titulo=nome, alt=alt))
    return itens, meta


if __name__ == '__main__':
    dias = sys.argv[1:] or [d for d in DIAS if DIAS[d]]
    itens, meta = montar(dias)
    por_pasta = {}
    for p, n, h, wh in itens: por_pasta.setdefault(p, []).append((n, h, wh))
    for p, lst in por_pasta.items():
        print('==', os.path.basename(p)); asyncio.run(renderizar(lst, p))
    if not sys.argv[1:]:
        json.dump(meta, open(os.path.join(G.RAIZ, 'gerador', 'semanas', 'lote-08-12-a-29-12.json'), 'w'), ensure_ascii=False, indent=1)
