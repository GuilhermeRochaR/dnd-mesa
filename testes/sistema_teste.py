#!/usr/bin/env python3
"""
A parte dos testes automáticos que é própria do SISTEMA DE JOGO (D&D 5ª edição):
a ficha inventada dos jogadores de teste, as regras dos dados e as rolagens que o Mestre falso faz.
O resto (testes/rodar_testes.py e testes/narrador_falso.py) é igual em todas as mesas.
"""

FICHA = """# Ficha — {nome}

- Jogador: {jogador}            - Campanha: Teste
- Raça: Anão da Colina            - Classe: Clérigo
- Nível: 2              - Experiência: 450
- Antecedente: Acólito            - Tendência: Leal e Bom
- Idade: 80            - Divindade: Moradin

## Atributos (Mod = (valor − 10) ÷ 2; teste = d20 + Mod; P = proficiente na salvaguarda)
| Atributo | Valor | Mod | Salvaguarda |
|---|---|---|---|
| Força | 14 | +2 | +2 |
| Destreza | 8 | -1 | -1 |
| Constituição | 15 | +2 | +2 |
| Inteligência | 10 | +0 | +0 |
| Sabedoria | 16 | +3 | +5 (P) |
| Carisma | 12 | +1 | +3 (P) |

## Vitais
- Pontos de Vida máx.: 19   atual: {pv}   temporários: {temp}
- Dados de Vida: 2d8 (restam 2)
- Classe de Armadura: 18
- Iniciativa: -1   - Deslocamento: 7,5 m
- Bônus de Proficiência: +2
- Percepção passiva: 13
- Inspiração: {insp}
- Condições: {cond}
- Exaustão: 0
- Salvaguardas contra a morte: sucessos 0   falhas 0
- Dinheiro: 15 po

## Perícias (P = proficiente; E = especialização, dobra a proficiência)
| Perícia | Atributo | Bônus | Prof |
|---|---|---|---|
| Intuição | Sab | +5 | P |
| Medicina | Sab | +5 | P |
| Religião | Int | +2 | P |
| Atletismo | For | +2 | |

## Ataques (bônus já somado: Mod + proficiência)
| Arma | Ataque | Dano | Tipo | Propriedades |
|---|---|---|---|---|
| Maça | +4 | 1d6+2 | concussão | |

## Magia
- Atributo de conjuração: Sabedoria   - CD das magias: 13   - Ataque mágico: +5
- Espaços de magia: 1º {esp}/3
| Magia | Nível | Notas |
|---|---|---|
| Chama Sagrada | truque | 1d8 radiante |
| Curar Ferimentos | 1 | 1d8 + 3 |

## Características e talentos
| Característica | Origem | Efeito |
|---|---|---|
| Domínio da Vida | Clérigo | curas extras |

## Equipamento
- Armadura: Brunea e escudo

## História
Guardiã do templo da forja.
"""

# como o painel de combate mostra um personagem com a ficha "ferida" (ficha(..., ferida=True))
FERIDA_NO_COMBATE = "PV 7/19 (+3 temp.) · Envenenado"

# rolagem de jogador que o Mestre falso faz no modo grupo (comando depois de "python ")
ROLAGEM_DO_JOGADOR = 'ferramentas/rolar.py teste 5 --cd 15 --nome Intuição --jogador "Bia" --motivo "O mercador mente?"'

# rolagens de exemplo: cada uma tem de virar um cartão de dados na interface (sistema.js: lerRolagens)
ROLAGENS_EXEMPLO = [
    ["teste", "5", "--cd", "15", "--nome", "Intuição", "--jogador", "Bia", "--motivo", "O mercador mente?"],
    ["teste", "2", "--cd", "10", "--vantagem", "--nome", "Atletismo"],
    ["salvaguarda", "-1", "--cd", "13", "--desvantagem", "--nome", "Destreza"],
    ["teste", "3", "--motivo", "Sem CD"],
    ["ataque", "4", "--ca", "13", "--dano", "1d6+2", "--motivo", "Maça no goblin"],
    ["dano", "2d6+3", "--critico"],
    ["morte", "--jogador", "Bia"],
    ["iniciativa", "-1", "--motivo", "Bia"],
    ["atributos"],
    ["rolar", "2d6+1d4+3"],
]
# o que a primeira rolagem de exemplo escreve (confere que o rolar.py funciona)
SAIDA_ROLAGEM = "TESTE Intuição +5"


def ficha(nome, jogador="", ferida=False):
    """ferida=True: 7 de 19 PV, 3 temporários, um espaço gasto e Envenenado."""
    return FICHA.format(nome=nome, jogador=jogador, pv=7 if ferida else 19, temp=3 if ferida else 0,
                        esp=2 if ferida else 3, insp="sim" if ferida else "não",
                        cond="Envenenado" if ferida else "nenhuma")


def testes_dados(rolar, check, secao):
    """As regras dos dados, com dados combinados (sem sorte)."""
    secao("Dados (regras do Livro do Jogador)")

    def com_dados(sequencias, f):
        filas = [list(s) for s in sequencias]
        original = rolar.dado
        rolar.dado = lambda lados, n=1: filas.pop(0)
        try:
            return f()
        finally:
            rolar.dado = original

    def res(seq, *a, **k):
        return com_dados(seq, lambda: rolar.teste(*a, **k)[1])

    check(res([[10]], 5, 15) == "SUCESSO", "10 + 5 = 15 contra CD 15: igual passa (p. 174)")
    check(res([[9]], 5, 15) == "FALHA", "9 + 5 = 14 contra CD 15: falha")
    check(res([[20]], -5, 20) == "FALHA", "num teste, 20 natural não é sucesso automático")
    check(res([[1]], 15, 10) == "SUCESSO", "num teste, 1 natural não é falha automática")
    t = com_dados([[4, 17]], lambda: rolar.teste(2, 15, vantagem=True))
    check(t[1] == "SUCESSO" and "Resultado: 17 +2 = 19" in t[0], "vantagem fica com o maior d20 (p. 174)", t[0])
    t = com_dados([[4, 17]], lambda: rolar.teste(2, 15, desvantagem=True))
    check(t[1] == "FALHA" and "Resultado: 4 +2 = 6" in t[0], "desvantagem fica com o menor d20")
    t = com_dados([[8]], lambda: rolar.teste(2, 15, vantagem=True, desvantagem=True))
    check("d20: [8]" in t[0], "vantagem e desvantagem juntas se anulam: um d20 só")
    t = com_dados([[9], [5]], lambda: rolar.ataque(4, 13, "1d6+2"))
    check(t[1] == "ACERTOU" and "dano 7" in t[0], "ataque 9 + 4 = 13 contra CA 13 acerta e rola o dano", t[0])
    t = com_dados([[20], [3, 6]], lambda: rolar.ataque(-5, 30, "1d6+2"))
    check(t[1] == "ACERTO CRÍTICO" and "2d6: [3, 6]" in t[0] and "dano 11" in t[0],
          "20 natural sempre acerta e dobra os dados de dano, não o modificador (p. 197)", t[0])
    t = com_dados([[1]], lambda: rolar.ataque(30, 5, "1d6"))
    check(t[1] == "ERROU", "1 natural sempre erra (p. 196)")
    t = com_dados([[19], [4, 4]], lambda: rolar.ataque(0, 25, "1d8", critico_em=19))
    check(t[1] == "ACERTO CRÍTICO", "margem de crítico ampliada (19-20)")
    t = com_dados([[2, 5, 6, 1]], lambda: rolar.dano("2d6+3", critico=True))
    check(t[1] == 17, "dano crítico: 4d6 + 3", t)
    check(com_dados([[10]], lambda: rolar.morte())[1] == "SUCESSO", "contra a morte: 10 é sucesso (p. 198)")
    check(com_dados([[9]], lambda: rolar.morte())[1] == "FALHA", "contra a morte: 9 é falha")
    check(com_dados([[1]], lambda: rolar.morte())[1] == "FALHA DUPLA", "contra a morte: 1 conta duas falhas")
    check(com_dados([[20]], lambda: rolar.morte())[1] == "20 NATURAL", "contra a morte: 20 volta com 1 PV")
    t = com_dados([[6, 6, 6, 1]] * 6, lambda: rolar.atributos())
    check(t[1] == [18] * 6, "atributos: 4d6 descartando o menor (p. 11)", t)
    t = com_dados([[2, 5], [3]], lambda: rolar.rolar_livre("2d6+1d4+3"))
    check(t[1] == [13], "rolagem livre 2d6+1d4+3", t)
    contagem = sum(1 for _ in range(8000) if rolar.dado(20)[0] == 20)
    check(250 < contagem < 560, f"d20 honesto: ~1/20 de vintes em 8000 rolagens ({contagem})")


# "- Situação: ..." que o Mestre escreve na ficha: as primeiras encerram o personagem, as outras não
SITUACOES_FIM = ["morto (sessão 3, sopro do dragão vermelho)", "aposentada (sessão 20, virou duquesa de Águas Profundas)",
                 "desintegrado pela magia do lich"]
SITUACOES_VIVO = ["caído, estável (sessão 4)", "preso pelos drows", "ferido, na estalagem"]


def testes_ficha(sistema, check):
    """A mesa lê da ficha os valores certos (é o que aparece no painel e no combate)."""
    f = sistema.ler_ficha(ficha("Teste Bia", "Bia", ferida=True), "teste-bia.md")
    cab = dict(f["cabecalho"])
    check(f["nome"] == "Teste Bia" and cab.get("Jogador") == "Bia" and cab.get("Classe") == "Clérigo"
          and cab.get("Raça") == "Anão da Colina", "nome, jogador, raça e classe vêm do cabeçalho", cab)
    a = {x["nome"]: (x["valor"], x["mod"], x["salv"], x["prof"]) for x in f["atributos"]}
    check(a.get("Sabedoria") == (16, 3, 5, True) and a.get("Destreza") == (8, -1, -1, False) and len(a) == 6,
          "os 6 atributos, com modificador e salvaguarda", a)
    check(f["pv"] == {"max": 19, "atual": 7} and f["pv_temp"] == 3, "PV e PV temporários", (f["pv"], f["pv_temp"]))
    check(f["ca"] == 18 and f["proficiencia"] == 2 and f["percepcao_passiva"] == 13, "CA, proficiência e percepção passiva")
    check(f["inspiracao"] is True, "a Inspiração")
    check(f["xp"] == 450 and f["nivel"] == 2, "nível e experiência")
    check(f["magia"]["espacos"] == [{"nivel": 1, "atual": 2, "max": 3}] and f["magia"]["cd"] == "13",
          "espaços de magia e CD", f["magia"])
    check(any(m.get("Magia") == "Curar Ferimentos" for m in f["magia"]["lista"]), "as magias", f["magia"]["lista"])
    check(any(p.get("Perícia") == "Intuição" and p.get("Prof") == "P" for p in f["pericias"]), "as perícias")
    check(any(x.get("Arma") == "Maça" and x.get("Dano") == "1d6+2" for x in f["ataques"]), "os ataques", f["ataques"])
    check(sistema.estado_ferimento(f) == FERIDA_NO_COMBATE, "PV e condições vão para o painel de combate",
          sistema.estado_ferimento(f))
    check(sistema.estado_ferimento(sistema.ler_ficha(ficha("Teste"), "t.md")) == "ileso", "com PV cheio: ileso")
    caido = ficha("Teste").replace("atual: 19", "atual: 0").replace("sucessos 0   falhas 0", "sucessos 1   falhas 2")
    check(sistema.estado_ferimento(sistema.ler_ficha(caido, "t.md")) == "Caído (0 PV) · morte 1✓ 2✗",
          "com 0 PV: caído, com as salvaguardas contra a morte")


def conferir_ficha_criada(f):
    """Uma ficha sorteada no criar-ficha.html: devolve a lista do que está fora das regras de criação (p. 11-15)."""
    p = []
    a = {x["nome"]: x for x in f["atributos"]}
    if len(a) != 6 or any(not 3 <= x["valor"] <= 20 for x in a.values()):
        p.append(f"atributos {a}")
        return p
    for x in a.values():
        if x["mod"] != (x["valor"] - 10) // 2:
            p.append(f"modificador errado em {x['nome']}")
    if not f["pv"] or f["pv"]["max"] < 1 or f["pv"]["max"] != f["pv"]["atual"]:
        p.append(f"PV {f['pv']}")
    if not f["ca"] or not 8 <= f["ca"] <= 21:
        p.append(f"CA {f['ca']}")
    if f["proficiencia"] != 2:
        p.append("proficiência ≠ +2 no nível 1")
    if sum(1 for x in a.values() if x["prof"]) != 2:
        p.append("a classe dá exatamente 2 salvaguardas")
    if len(f["pericias"]) != 18:
        p.append(f"{len(f['pericias'])} perícias na tabela (são 18)")
    if sum(1 for x in f["pericias"] if x.get("Prof")) < 3:
        p.append("poucas perícias proficientes")
    if not f["ataques"]:
        p.append("sem ataque")
    cab = dict(f["cabecalho"])
    if not cab.get("Raça") or not cab.get("Classe") or not cab.get("Antecedente"):
        p.append("sem raça, classe ou antecedente")
    conjura = cab.get("Classe") in ("Bardo", "Bruxo", "Clérigo", "Druida", "Feiticeiro", "Mago")
    if conjura and not f["magia"]["espacos"]:
        p.append("conjurador sem espaços de magia")
    if conjura and len(f["magia"]["lista"]) < 3:
        p.append("conjurador sem magias")
    return p
