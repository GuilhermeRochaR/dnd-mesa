#!/usr/bin/env python3
"""
Rolador de dados para Dungeons & Dragons, 5ª edição (Livro do Jogador; páginas = páginas do livro.txt / PDF).

Regras implementadas:
  - teste (de habilidade ou perícia) e salvaguarda (teste de resistência): d20 + modificador contra a CD;
    igual ou maior passa (p. 174-180). CDs típicas: 5 muito fácil, 10 fácil, 15 média, 20 difícil,
    25 muito difícil, 30 quase impossível. Em testes e salvaguardas, 20 e 1 naturais NÃO são automáticos
  - vantagem / desvantagem: rola 2d20 e usa o maior / o menor; as duas juntas se anulam (p. 174)
  - ataque: d20 + bônus de ataque contra a CA; 20 natural sempre acerta e é crítico (dados de dano em dobro);
    1 natural sempre erra (p. 194-195). --critico-em 19 para quem amplia a margem (Campeão)
  - dano: expressão de dados; no crítico, os dados rolam em dobro (o modificador não) (p. 196)
  - morte: salvaguarda contra a morte, d20 sem modificador: 10+ sucesso, 9- falha; 1 natural = duas falhas;
    20 natural = volta com 1 PV; 3 sucessos = estável, 3 falhas = morte (p. 197)
  - iniciativa: d20 + modificador de Destreza (p. 189)
  - atributos: 4d6 descartando o menor, seis vezes (p. 11)

Uso:
  python ferramentas/rolar.py teste MOD [--cd N] [--vantagem | --desvantagem] [--nome "Atletismo"] [--motivo "..."]
  python ferramentas/rolar.py salvaguarda MOD [--cd N] [--vantagem | --desvantagem] [--nome "Destreza"]
  python ferramentas/rolar.py ataque BONUS --ca N [--dano "1d8+3"] [--vantagem | --desvantagem] [--critico-em 19]
  python ferramentas/rolar.py dano "2d6+3" [--critico]
  python ferramentas/rolar.py morte
  python ferramentas/rolar.py iniciativa MOD [--motivo "Nome"]
  python ferramentas/rolar.py atributos
  python ferramentas/rolar.py rolar EXPR [--vezes N]                 (EXPR: "1d20", "2d6+1d4+3", "4d6")
  (todos aceitam --para "Nome": no modo grupo, só esse jogador vê a rolagem)
  (todos aceitam --jogador "Nome": a rolagem é do personagem desse jogador, e na interface é ele quem toca no botão
   para rolar; sem --jogador, é rolagem de PdM ou monstro e os dados rolam sozinhos)

Exemplos:
  python ferramentas/rolar.py teste 5 --cd 15 --nome "Atletismo" --jogador "Thorin" --motivo "Escalar o muro"
  python ferramentas/rolar.py ataque 5 --ca 13 --dano "1d8+3" --jogador "Thorin" --motivo "Espada longa no orc"
  python ferramentas/rolar.py salvaguarda 2 --cd 13 --nome "Destreza" --jogador "Lia" --motivo "Bola de fogo"
"""
import argparse
import datetime
import os
import pathlib
import re
import secrets
import sys

RAIZ = pathlib.Path(os.environ.get("MESA_DADOS") or pathlib.Path(__file__).resolve().parent.parent)   # dados da mesa (MESA_DADOS: perfil do menu)
LOG = RAIZ / "campanha" / "rolagens.log"

_rng = secrets.SystemRandom()

CDS = [(30, "quase impossível"), (25, "muito difícil"), (20, "difícil"), (15, "média"), (10, "fácil"),
       (0, "muito fácil")]


def dado(lados, n=1):
    """n dados de `lados` faces (1..lados)."""
    return [_rng.randint(1, lados) for _ in range(n)]


def registrar(linha):
    try:
        LOG.parent.mkdir(parents=True, exist_ok=True)
        carimbo = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with LOG.open("a", encoding="utf-8") as f:
            f.write(f"[{carimbo}] {linha}\n")
    except OSError:
        pass  # o log é conveniência; a rolagem continua valendo


def erro(msg):
    print(f"Erro: {msg}", file=sys.stderr)
    raise SystemExit(2)


def nome_cd(cd):
    for limite, nome in CDS:
        if cd >= limite:
            return nome
    return "muito fácil"


def sinal(n):
    return f"+{n}" if n >= 0 else str(n)


def d20(vantagem=False, desvantagem=False):
    """(dados, escolhido, modo): com vantagem e desvantagem juntas, rola um só (p. 174)."""
    if vantagem and not desvantagem:
        d = dado(20, 2)
        return d, max(d), "vantagem"
    if desvantagem and not vantagem:
        d = dado(20, 2)
        return d, min(d), "desvantagem"
    d = dado(20, 1)
    return d, d[0], ""


# ---------------------------------------------------------------- teste e salvaguarda

def teste(mod, cd=None, vantagem=False, desvantagem=False, nome="", motivo="", tipo="TESTE"):
    d, nat, modo = d20(vantagem, desvantagem)
    total = nat + mod
    partes = [f"{tipo} {nome + ' ' if nome else ''}{sinal(mod)}"]
    if cd is not None:
        partes.append(f"CD {cd} ({nome_cd(cd)})")
    if modo:
        partes.append(modo)
    linhas = [" · ".join(partes) + (f" — {motivo}" if motivo else ""),
              f"d20: {d}", f"Resultado: {nat} {sinal(mod)} = {total}"]
    if cd is None:
        res = f"TOTAL {total}"
        linhas.append(f"=> TOTAL {total}" + (" (20 natural)" if nat == 20 else " (1 natural)" if nat == 1 else ""))
    elif total >= cd:
        res = "SUCESSO"
        linhas.append(f"=> SUCESSO ({total} contra CD {cd})")
    else:
        res = "FALHA"
        linhas.append(f"=> FALHA ({total} contra CD {cd}, faltou {cd - total})")
    return "\n".join(linhas), res


# ---------------------------------------------------------------- dano

def termos(expr):
    e = expr.replace(" ", "").lower()
    if not re.fullmatch(r"[+-]?(\d*d\d+|\d+)([+-](\d*d\d+|\d+))*", e):
        erro(f"expressão de dados inválida: {expr!r} (use algo como 2d6+3)")
    out = []
    for s, t in re.findall(r"([+-]?)(\d*d\d+|\d+)", e):
        neg = s == "-"
        if "d" in t:
            q, l = t.split("d")
            q = int(q or 1)
            if not 1 <= q <= 100 or int(l) < 2:
                erro(f"dados demais ou dado inválido: {t}")
            out.append(("d", q, int(l), neg))
        else:
            out.append(("n", int(t), 0, neg))
    return out


def rolar_expr(expr, critico=False):
    """(linhas 'NdM: [..]', soma dos dados, fixo, total). No crítico, cada grupo de dados rola em dobro."""
    linhas, soma, fixo = [], 0, 0
    for tipo, q, l, neg in termos(expr):
        if tipo == "d":
            q2 = q * 2 if critico else q
            v = dado(l, q2)
            linhas.append(f"{'-' if neg else ''}{q2}d{l}: {v}")
            soma += -sum(v) if neg else sum(v)
        else:
            fixo += -q if neg else q
    return linhas, soma, fixo, max(0, soma + fixo) if expr else 0


def dano(expr, critico=False, motivo=""):
    linhas = [f"DANO {expr}" + (" · crítico (dados em dobro)" if critico else "") + (f" — {motivo}" if motivo else "")]
    ld, soma, fixo, total = rolar_expr(expr, critico)
    linhas += ld
    linhas.append(f"Soma: {soma} {sinal(fixo)} = {total}")
    linhas.append(f"=> DANO {total}")
    return "\n".join(linhas), total


# ---------------------------------------------------------------- ataque

def ataque(bonus, ca, dano_expr="", vantagem=False, desvantagem=False, critico_em=20, nome="", motivo=""):
    d, nat, modo = d20(vantagem, desvantagem)
    total = nat + bonus
    partes = [f"ATAQUE {nome + ' ' if nome else ''}{sinal(bonus)}", f"contra CA {ca}"]
    if dano_expr:
        partes.append(f"dano {dano_expr}")
    if modo:
        partes.append(modo)
    linhas = [" · ".join(partes) + (f" — {motivo}" if motivo else ""),
              f"d20: {d}", f"Resultado: {nat} {sinal(bonus)} = {total}"]
    if nat == 1:
        linhas.append("=> ERROU (1 natural: erra sempre, p. 194)")
        return "\n".join(linhas), "ERROU"
    crit = nat >= critico_em
    if crit or total >= ca:
        if dano_expr:
            ld, soma, fixo, tot = rolar_expr(dano_expr, crit)
            linhas += ld
            linhas.append(f"Dano: {soma} {sinal(fixo)} = {tot}")
        if crit:
            linhas.append(f"=> ACERTO CRÍTICO ({nat} natural: dados de dano em dobro"
                          + (f"; dano {tot})" if dano_expr else ")"))
            return "\n".join(linhas), "ACERTO CRÍTICO"
        linhas.append(f"=> ACERTOU ({total} contra CA {ca}" + (f"; dano {tot})" if dano_expr else ")"))
        return "\n".join(linhas), "ACERTOU"
    linhas.append(f"=> ERROU ({total} contra CA {ca})")
    return "\n".join(linhas), "ERROU"


# ---------------------------------------------------------------- morte, iniciativa, atributos, livre

def morte(motivo=""):
    d = dado(20, 1)
    n = d[0]
    linhas = ["SALVAGUARDA CONTRA A MORTE" + (f" — {motivo}" if motivo else ""), f"d20: {d}"]
    if n == 20:
        res = "20 NATURAL"
        linhas.append("=> 20 NATURAL (recupera 1 PV e acorda, p. 197)")
    elif n == 1:
        res = "FALHA DUPLA"
        linhas.append("=> FALHA DUPLA (1 natural: conta duas falhas, p. 197)")
    elif n >= 10:
        res = "SUCESSO"
        linhas.append(f"=> SUCESSO ({n}: três sucessos = estável)")
    else:
        res = "FALHA"
        linhas.append(f"=> FALHA ({n}: três falhas = morte)")
    return "\n".join(linhas), res


def iniciativa(mod, motivo=""):
    d = dado(20, 1)
    total = d[0] + mod
    linhas = [f"INICIATIVA {sinal(mod)}" + (f" — {motivo}" if motivo else ""),
              f"d20: {d}", f"Resultado: {d[0]} {sinal(mod)} = {total}", f"=> INICIATIVA {total}"]
    return "\n".join(linhas), total


def atributos(motivo=""):
    linhas = ["ATRIBUTOS 4d6, descarta o menor (p. 11)" + (f" — {motivo}" if motivo else "")]
    valores = []
    for _ in range(6):
        d = dado(6, 4)
        v = sum(d) - min(d)
        valores.append(v)
        linhas.append(f"4d6: {d}")
    linhas.append(f"=> {', '.join(map(str, valores))}")
    return "\n".join(linhas), valores


def rolar_livre(expr, vezes=1, motivo=""):
    linhas = [f"ROLAGEM {expr}" + (f" — {motivo}" if motivo else "")]
    totais = []
    for _ in range(max(1, min(vezes, 20))):
        ld, soma, fixo, _t = rolar_expr(expr)
        linhas += ld
        totais.append(soma + fixo)
    linhas.append(f"=> {', '.join(map(str, totais))}")
    return "\n".join(linhas), totais


# ---------------------------------------------------------------- linha de comando

def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    comum = argparse.ArgumentParser(add_help=False)
    comum.add_argument("--motivo", default="")
    comum.add_argument("--para", default="", help="modo grupo: só esse jogador vê")
    comum.add_argument("--jogador", default="", help="a rolagem é do personagem desse jogador")
    p = argparse.ArgumentParser(description="Dados de D&D 5e (d20)")
    sub = p.add_subparsers(dest="modo", required=True)

    def vant(sp):
        g = sp.add_mutually_exclusive_group()
        g.add_argument("--vantagem", action="store_true")
        g.add_argument("--desvantagem", action="store_true")

    for nome in ("teste", "salvaguarda"):
        t = sub.add_parser(nome, help="d20 + modificador contra a CD", parents=[comum])
        t.add_argument("mod", type=int)
        t.add_argument("--cd", type=int, default=None)
        t.add_argument("--nome", default="", help="a habilidade ou a perícia (Atletismo, Destreza...)")
        vant(t)
    a = sub.add_parser("ataque", help="d20 + bônus de ataque contra a CA (rola o dano se acertar)", parents=[comum])
    a.add_argument("bonus", type=int)
    a.add_argument("--ca", type=int, required=True)
    a.add_argument("--dano", default="", help='dano da arma, ex.: "1d8+3"')
    a.add_argument("--critico-em", type=int, default=20)
    a.add_argument("--nome", default="")
    vant(a)
    d = sub.add_parser("dano", help="rola o dano", parents=[comum])
    d.add_argument("expr")
    d.add_argument("--critico", action="store_true", help="dados em dobro")
    sub.add_parser("morte", help="salvaguarda contra a morte", parents=[comum])
    i = sub.add_parser("iniciativa", help="d20 + Destreza", parents=[comum])
    i.add_argument("mod", type=int)
    sub.add_parser("atributos", help="4d6 descartando o menor, seis vezes", parents=[comum])
    r = sub.add_parser("rolar", help="rolagem livre, por exemplo 1d20 ou 2d6+3", parents=[comum])
    r.add_argument("expr")
    r.add_argument("--vezes", type=int, default=1)
    args = p.parse_args()

    if args.modo in ("teste", "salvaguarda"):
        texto, _ = teste(args.mod, args.cd, args.vantagem, args.desvantagem, args.nome, args.motivo,
                         "TESTE" if args.modo == "teste" else "SALVAGUARDA")
    elif args.modo == "ataque":
        texto, _ = ataque(args.bonus, args.ca, args.dano, args.vantagem, args.desvantagem, args.critico_em,
                          args.nome, args.motivo)
    elif args.modo == "dano":
        texto, _ = dano(args.expr, args.critico, args.motivo)
    elif args.modo == "morte":
        texto, _ = morte(args.motivo)
    elif args.modo == "iniciativa":
        texto, _ = iniciativa(args.mod, args.motivo)
    elif args.modo == "atributos":
        texto, _ = atributos(args.motivo)
    else:
        texto, _ = rolar_livre(args.expr, args.vezes, args.motivo)
    print("🎲 " + texto)
    registrar(texto.replace("\n", " | ") + (f" | jogador: {args.jogador}" if args.jogador else "")
              + (f" | para: {args.para}" if args.para else ""))


if __name__ == "__main__":
    main()
