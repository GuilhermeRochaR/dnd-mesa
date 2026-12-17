#!/usr/bin/env python3
"""
O que esta mesa tem de próprio do SISTEMA DE JOGO: Dungeons & Dragons, 5ª edição (Livro do Jogador em português).

As mesas (Vampiro, Lobisomem, Chamado de Cthulhu, Mighty Blade, D&D) usam o mesmo MOTOR (interface, modo grupo,
voz, trilha, notas, itens, combate, atualização, testes). Tudo o que muda de um jogo para outro fica em poucos arquivos:
  ferramentas/sistema.py      este: nomes, textos, leitura da ficha, climas da trilha, prompts de criação
  ferramentas/sistema.js      ficha no painel, resumo no celular e o desenho dos dados na interface
  ferramentas/sistema.css     cores e fontes da interface
  ferramentas/glossario.js    explicações ao passar o mouse
  ferramentas/rolar.py        os dados do sistema
  ferramentas/criar-ficha.html, personagens/ficha-modelo.md, regras/, modelos/, CLAUDE.md, testes/sistema_teste.py
O resto é igual em todas as mesas (veja sincronizar_motor.py na pasta RPG).
"""
import re

ID = "dnd"
NOME = "D&D"
NOME_COMPLETO = "Dungeons & Dragons (5ª edição)"
MESA = "Mesa de D&D"
TITULO = "DUNGEONS & DRAGONS"             # topo da interface
REPO = "dnd-mesa"                         # nome do repositório (User-Agent das consultas ao GitHub)
PORTA = 8769                              # porta da interface (cada sistema tem a sua: dá para abrir duas mesas)

# estado-atual.md: o campo de tempo da cena e como ele aparece no painel
CAMPO_TEMPO = "Dia e hora no jogo"
ROTULO_TEMPO = "Quando"
CAMPOS_CENA = ("Sessão atual", CAMPO_TEMPO, "Local", "Clima e luz", "Voz", "Trilha sonora")

# o que aparece ao lado do nome do personagem nas listas de fichas
CAMPO_DESTAQUE = "Classe"

# um personagem por jogador em cada campanha: outro só depois que o atual sai de jogo de vez
FIM_PERSONAGEM = "morte ou aposentadoria"
MORTE = re.compile(r"^[\s\-*]*Situa[çc][ãa]o\s*:\s*\**\s*(morto|morta|morte|morreu|aposentad[oa]|petrificad[oa] para sempre|"
                   r"desintegrad[oa]|perdid[oa] para sempre|devorad[oa])", re.I | re.M)

# o que o jogador marca junto com a ação (caixinhas), escrito para o Mestre
OPCAO_1_SIM = "pode gastar a Inspiração (vantagem) se tiver e o teste for importante"
OPCAO_1_NAO = "não gasta Inspiração"
OPCAO_2_SIM = "pode gastar um recurso da classe que ajude (espaço de magia, Fúria, Inspiração de Bardo, Surto de Ação...)"

# senha do modo grupo: duas palavras do clima do jogo + número
PALAVRAS_SENHA = ["dragão", "masmorra", "d20", "taverna", "grifo", "beholder", "goblin", "elfo", "anão", "mago",
                  "pergaminho", "poção"]

# ilustrações
ESTILO_IMAGEM = ("classic Dungeons and Dragons fantasy illustration, oil painting, heroic adventurers, dramatic "
                 "lighting, detailed fantasy setting, no text, no letters")
GENERO_DESENHO = "ilustração de livro de D&D (pintura a óleo de fantasia heroica)"
TOM_IMAGEM = "cor"   # ilustrações na tela: "pb" (preto e branco), "sepia" (gravura antiga) ou "cor" (como vieram)

# microfone (Whisper): termos do jogo para ele acertar a grafia
VOCABULARIO = ("Dungeons & Dragons, Mestre, d20, vantagem, desvantagem, Classe de Armadura, CD, salvaguarda, "
               "Força, Destreza, Constituição, Inteligência, Sabedoria, Carisma, proficiência, Inspiração, truque, "
               "espaço de magia, Bárbaro, Bruxo, Clérigo, Druida, Feiticeiro, Ladino, Monge, Paladino, Patrulheiro, "
               "Draconato, Tiefling, Halfling, Meio-Orc, goblin, kobold, beholder, Faerûn, Águas Profundas.")

# trilha sonora: climas (uma pasta cada em ferramentas/trilha/) e a reserva de quem estiver vazio
CLIMAS = ("calmo", "cidade", "natureza", "misterio", "tensao", "combate", "medo", "sagrado", "ritual", "triste",
          "horror", "taverna", "masmorra", "viagem", "chefe", "vitoria")
RESERVA_TRILHA = {"combate": "tensao", "horror": "medo", "medo": "tensao", "tensao": "misterio",
                  "ritual": "misterio", "sagrado": "calmo", "cidade": "calmo", "natureza": "calmo",
                  "triste": "calmo", "taverna": "cidade", "masmorra": "tensao", "viagem": "natureza",
                  "chefe": "combate", "vitoria": "calmo"}
CLIMA_INICIAL = "cidade"

# criação de personagem conversando com o Mestre
ESTILOS_CRIACAO = {
    "rapido": ("RÁPIDO, por perguntas, como nos RPGs de computador antigos que montam o herói a partir de dilemas "
               "(estilo dos primeiros Elder Scrolls): faça de 7 a 9 perguntas curtas e situacionais, UMA por vez, cada uma "
               "com 3 ou 4 respostas numeradas (e a opção de responder com as próprias palavras). Das respostas, deduza a "
               "Raça (e sub-raça), a Classe, o Antecedente, a distribuição dos valores de habilidade (o conjunto padrão "
               "15, 14, 13, 12, 10, 8, p. 11), as perícias, as magias iniciais e a tendência. No fim mostre a ficha "
               "proposta, explique em poucas linhas por que cada escolha saiu assim e pergunte se o jogador quer trocar "
               "algo antes de salvar."),
    "detalhado": ("DETALHADO, passo a passo (p. 11-15): Raça e sub-raça (cap. 2); Classe (cap. 3); valores de habilidade "
                  "(rolar 4d6 com rolar.py atributos --jogador, o conjunto padrão 15/14/13/12/10/8 ou 27 pontos); descrever "
                  "o personagem com tendência, personalidade e Antecedente (cap. 4); equipamento inicial da classe e do "
                  "antecedente (cap. 5); PV, CA, ataques, perícias e magias. Em cada passo, ofereça várias opções com uma "
                  "frase sobre cada uma, explique as regras em palavras simples e deixe o jogador decidir. Um passo por "
                  "mensagem."),
}
CRIACAO_REGRAS = ("a ficha de personagem de D&D 5ª edição, pelas regras de criação do Livro do Jogador "
                  "(p. 11-15; tabelas de raças, classes e antecedentes em regras/resumo.md; regras em regras/livro.txt)")
CRIACAO_CRONICA = "o mundo (Reinos Esquecidos ou outro), a cidade de partida, a ameaça e o tom"
CRIACAO_LIVRE = "QUALQUER raça, classe e antecedente do Livro do Jogador"

# textos da página (interface.html: %%CHAVE%%)
TEXTOS = {
    "MESA": MESA,
    "TITULO": TITULO,
    "COR_TEMA": "#140b0b",
    "FONTES": "https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@700&family=Cinzel:wght@500;700&family=Crimson+Pro:ital,wght@0,400;0,600;1,400&display=swap",
    "OPC1_DICA": "Se a ação pedir um teste importante, o Mestre pode gastar a sua Inspiração para dar vantagem "
                 "(se você tiver). Assim ele não precisa perguntar.",
    "OPC1_ROTULO": "⭐ Uso Inspiração",
    "OPC1_CURTO": "⭐ Inspiração",
    "OPC1_TITULO": "gasta a Inspiração se for importante",
    "OPC1_ICONE": "⭐",
    "OPC2_DICA": "Se ajudar, o Mestre pode gastar um recurso da sua classe nessa ação (espaço de magia, Fúria, "
                 "Inspiração de Bardo, Surto de Ação, Ki...). Ele diz o que usou e desconta na ficha.",
    "OPC2_ROTULO": "🔥 Uso recurso",
    "OPC2_CURTO": "🔥 recurso",
    "OPC2_TITULO": "pode gastar recurso de classe",
    "OPC2_ICONE": "🔥",
    "OPC2_LONGO": "se ajudar",
    "ESCOLHA_LIVRE": "qualquer raça, classe e antecedente",
    "ESCOLHA_LIVRE_LONGA": "qualquer raça, classe e antecedente do Livro do Jogador vale",
    "ETAPAS_CRIACAO": "raça, classe, atributos, antecedente, equipamento, magias…",
    "EXEMPLO_IDEIA": "Ex.: uma tiefling bruxa que fez um pacto para salvar a irmã; um anão clérigo de forja; um halfling ladino que deve dinheiro à guilda errada…",
    "ILUSTRA_CLIMA": "no clima das ilustrações dos livros de D&D",
    "DUVIDA_EXEMPLO": "como funciona vantagem, quantos espaços de magia eu tenho, o que é ataque de oportunidade",
    "FIM_PERSONAGEM": FIM_PERSONAGEM,
}


# ================================================================ leitura da ficha (personagens/*.md)

def numero(txt):
    m = re.match(r"\s*[+]?\s*(-?\d+)", txt or "")
    return int(m.group(1)) if m else None


def linhas_tabela(bloco):
    linhas = []
    for l in bloco.splitlines():
        l = l.strip()
        if not l.startswith("|"):
            continue
        celulas = [c.strip() for c in l.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) or c == "" for c in celulas):
            continue
        linhas.append(celulas)
    return linhas


def separar(md):
    """(topo, {título da seção: corpo}) de uma ficha em Markdown."""
    secoes = {}
    partes = re.split(r"^## +", md, flags=re.M)
    for p in partes[1:]:
        titulo, _, corpo = p.partition("\n")
        secoes[titulo.strip()] = corpo
    return partes[0], secoes


def cabecalho(topo):
    """As linhas "- Chave: valor   - Chave: valor" do topo da ficha, em pares [chave, valor]."""
    cab = []
    for l in topo.splitlines():
        if l.startswith("- "):
            for item in re.split(r"\s{2,}-\s+|\s+-\s+(?=[A-ZÀ-Ú][^:]{0,25}:)", l[2:]):
                k, _, v = item.partition(":")
                if k.strip():
                    cab.append([k.strip(), v.strip()])
    return cab


ATRIBUTOS = ["Força", "Destreza", "Constituição", "Inteligência", "Sabedoria", "Carisma"]
CURTOS = {"for": "Força", "força": "Força", "forca": "Força", "des": "Destreza", "destreza": "Destreza",
          "con": "Constituição", "constituição": "Constituição", "constituicao": "Constituição",
          "int": "Inteligência", "inteligência": "Inteligência", "inteligencia": "Inteligência",
          "sab": "Sabedoria", "sabedoria": "Sabedoria", "car": "Carisma", "carisma": "Carisma"}


def mod(valor):
    return (valor - 10) // 2


def ler_atributos(bloco):
    achados = {}
    for l in linhas_tabela(bloco):
        nome = CURTOS.get(l[0].lower().strip("* "))
        if nome and len(l) > 1 and numero(l[1]) is not None:
            v = numero(l[1])
            m = numero(l[2]) if len(l) > 2 and numero(l[2]) is not None else mod(v)
            salv = l[3] if len(l) > 3 else ""
            achados[nome] = {"nome": nome, "valor": v, "mod": m,
                             "salv": numero(salv) if numero(salv) is not None else m,
                             "prof": bool(re.search(r"\bP\b|✓|\*", salv))}
    return [achados[n] for n in ATRIBUTOS if n in achados]


def max_atual(texto, rotulo):
    """"Pontos de Vida máx.: 60   atual: 45" -> {"max": 60, "atual": 45} (atual vazio = igual ao máximo)."""
    m = re.search(rf"{rotulo}[^\n:]*?máx(?:imo|\.)?\s*:?\s*(\d+)(?:[^\n]*?atual\s*:?\s*(-?\d+))?", texto, re.I)
    if not m:
        return None
    mx = int(m.group(1))
    return {"max": mx, "atual": int(m.group(2)) if m.group(2) else mx}


def sim(texto, rotulo):
    m = re.search(rf"{rotulo}\s*:\s*([^\n-]*)", texto, re.I)
    return bool(m) and bool(re.match(r"\s*(sim|s\b|x\b|\[x\]|marcad)", m.group(1), re.I))


def valor_campo(texto, rotulo):
    m = re.search(rf"{rotulo}\s*:\s*([^\n]*?)(?:\s{{2,}}-|\s+-\s+[A-ZÀ-Ú]|$)", texto, re.I | re.M)
    return m.group(1).strip() if m else ""


def ler_tabela(bloco):
    linhas = linhas_tabela(bloco)
    if not linhas:
        return []
    cab = linhas[0]
    return [dict(zip(cab, l)) for l in linhas[1:] if l and l[0]]


def ler_lista(bloco):
    out = []
    for l in bloco.splitlines():
        m = re.match(r"\s*-\s*([^:]+):\s*(.*)$", l)
        if m and m.group(2).strip():
            out.append([m.group(1).strip(), m.group(2).strip()])
    return out


def ler_espacos(texto):
    """"1º 2/3 · 2º 1/2" (atual/máx.) -> [{"nivel": 1, "atual": 2, "max": 3}, ...]."""
    return [{"nivel": int(n), "atual": int(a), "max": int(m)}
            for n, a, m in re.findall(r"(\d)\s*[º°o]\s*(?:n[ií]vel\s*)?:?\s*(\d+)\s*/\s*(\d+)", texto or "")]


def ler_ficha(md, arquivo=""):
    """Ficha em Markdown -> dados para o painel (sistema.js desenha). Sempre com "nome" e "cabecalho"."""
    topo, secoes = separar(md)

    def secao(prefixo):
        for t, c in secoes.items():
            if t.lower().startswith(prefixo.lower()):
                return c
        return ""

    nome = re.search(r"^#\s*(?:Ficha\s*[—-]\s*)?(.+)$", topo, re.M)
    vit = secao("Vitais")
    mag = secao("Magia")
    xp = re.search(r"Experi[êe]ncia\s*:\s*(\d+)", topo, re.I)
    nivel = re.search(r"N[íi]vel\s*:\s*(\d+)", topo, re.I)
    temp = re.search(r"tempor[áa]rios\s*:?\s*(\d+)", vit, re.I)
    morte = re.search(r"contra a morte\s*:\s*sucessos\s*(\d)\D+?falhas\s*(\d)", vit, re.I)
    extras = {}
    for t in ("Proficiências", "Equipamento", "Personalidade", "História", "Notas"):
        c = secao(t).strip()
        if c:
            extras[t] = c
    return {
        "arquivo": arquivo,
        "nome": nome.group(1).strip() if nome else arquivo.rsplit(".", 1)[0],
        "cabecalho": cabecalho(topo),
        "nivel": int(nivel.group(1)) if nivel else None,
        "xp": int(xp.group(1)) if xp else None,
        "atributos": ler_atributos(secao("Atributos")),
        "pv": max_atual(vit, "Pontos de Vida"),
        "pv_temp": int(temp.group(1)) if temp else 0,
        "dados_vida": valor_campo(vit, "Dados de Vida"),
        "ca": numero(valor_campo(vit, "Classe de Armadura")),
        "iniciativa": valor_campo(vit, "Iniciativa"),
        "deslocamento": valor_campo(vit, "Deslocamento"),
        "proficiencia": numero(valor_campo(vit, "Bônus de Proficiência")),
        "percepcao_passiva": numero(valor_campo(vit, "Percepção passiva")),
        "inspiracao": sim(vit, "Inspiração"),
        "condicoes": valor_campo(vit, "Condições"),
        "exaustao": numero(valor_campo(vit, "Exaustão")) or 0,
        "morte": {"sucessos": int(morte.group(1)), "falhas": int(morte.group(2))} if morte else {"sucessos": 0, "falhas": 0},
        "dinheiro": valor_campo(vit, "Dinheiro"),
        "pericias": ler_tabela(secao("Perícias")),
        "ataques": ler_tabela(secao("Ataques")),
        "magia": {"atributo": valor_campo(mag, "Atributo de conjuração"), "cd": valor_campo(mag, "CD das magias"),
                  "ataque": valor_campo(mag, "Ataque mágico"), "espacos": ler_espacos(valor_campo(mag, "Espaços de magia")),
                  "lista": ler_tabela(mag)},
        "caracteristicas": ler_tabela(secao("Características")),
        "extras": extras,
    }


def estado_ferimento(ficha):
    """Como o personagem está, em poucas palavras, para o painel de combate ("" se a ficha não diz)."""
    f = ficha or {}
    pv = f.get("pv")
    if not pv or pv["max"] <= 0:
        return ""
    if pv["atual"] <= 0:
        m = f.get("morte") or {}
        estado = "Caído (0 PV)"
        if m.get("sucessos") or m.get("falhas"):
            estado += f" · morte {m.get('sucessos', 0)}✓ {m.get('falhas', 0)}✗"
    elif pv["atual"] >= pv["max"]:
        estado = "ileso"
    else:
        estado = f"PV {pv['atual']}/{pv['max']}"
    if f.get("pv_temp"):
        estado += f" (+{f['pv_temp']} temp.)"
    cond = (f.get("condicoes") or "").strip()
    if cond and not re.match(r"(nenhuma|não|nao|-|—)$", cond, re.I):
        estado += f" · {cond}"
    if f.get("exaustao"):
        estado += f" · exaustão {f['exaustao']}"
    return estado
