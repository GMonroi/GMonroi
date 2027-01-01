"""Gera os cartões do README a partir da API do GitHub.

Uso: GITHUB_TOKEN=... python scripts/gerar_svg.py <usuario> <pasta_de_saida>
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path

LARGURA, ALTURA = 310, 190
TELA = LARGURA + 22  # respiro entre os cartões
SEMANAS = 12
BRASILIA = timezone(timedelta(hours=-3))
MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()
FONTE = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

TEMAS = {
    "light": {
        "texto": "#1f2328", "apoio": "#59636e", "eixo": "#d1d9e0", "outras": "#8c959f",
        "cores": ["#257de0", "#f47230", "#00b894", "#f2a600"],
    },
    "dark": {
        "texto": "#f0f6fc", "apoio": "#9198a1", "eixo": "#3d444d", "outras": "#6e7681",
        "cores": ["#338ced", "#e76624", "#00a888", "#d28e05"],
    },
}
# Cada linguagem mantém a própria cor, mesmo que a ordem mude.
COR_FIXA = {"TypeScript": 0, "Python": 1, "HTML": 2, "JavaScript": 3}

CONSULTA = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      nodes {
        name
        pushedAt
        languages(first: 20, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
  }
}
"""


def consultar(login):
    pedido = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": CONSULTA, "variables": {"login": login}}).encode(),
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "Content-Type": "application/json",
            "User-Agent": "perfil-svg",
        },
    )
    with urllib.request.urlopen(pedido, timeout=30) as resposta:
        corpo = json.load(resposta)
    if corpo.get("errors") or not corpo.get("data", {}).get("user"):
        sys.exit(f"Resposta inesperada do GitHub: {corpo.get('errors')}")
    return corpo["data"]["user"]


def por_extenso(dia, ano=True):
    texto = f"{dia.day} {MESES[dia.month - 1]}"
    return f"{texto} {dia.year}" if ano else texto


def percentual(valor):
    return "menos de 1%" if valor < 0.01 else f"{valor:.0%}"


def somar_linguagens(repos):
    total = {}
    for repo in repos:
        for item in repo["languages"]["edges"]:
            nome = item["node"]["name"]
            total[nome] = total.get(nome, 0) + item["size"]
    soma = sum(total.values())
    if not soma:
        return []
    ordem = sorted(total.items(), key=lambda par: -par[1])
    principais = [(nome, tam / soma) for nome, tam in ordem[:4] if tam / soma >= 0.01]
    resto = 1 - sum(parte for _, parte in principais)
    return principais + ([("Outras", resto)] if resto > 0.0005 else [])


def escolher_cores(linguagens, tema):
    livres = [i for i in range(4) if i not in {COR_FIXA.get(n) for n, _ in linguagens}]
    cores = []
    for nome, _ in linguagens:
        if nome == "Outras":
            cores.append(tema["outras"])
        else:
            indice = COR_FIXA[nome] if nome in COR_FIXA else livres.pop(0)
            cores.append(tema["cores"][indice])
    return cores


def moldura(tema, titulo, apoio, descricao, corpo):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{TELA}" height="{ALTURA}" viewBox="0 0 {TELA} {ALTURA}" role="img">
<title>{escape(descricao)}</title>
<style>
text {{ font-family: {FONTE}; font-size: 13px; fill: {tema['texto']} }}
.titulo {{ font-size: 15px; font-weight: 600 }}
.apoio {{ font-size: 12px; fill: {tema['apoio']} }}
.num {{ font-variant-numeric: tabular-nums }}
.sobe {{ transform-box: fill-box; transform-origin: bottom; animation: sobe .7s ease-out backwards }}
.abre {{ transform-origin: 0 0; animation: abre .7s ease-out backwards }}
@keyframes sobe {{ from {{ transform: scaleY(0) }} }}
@keyframes abre {{ from {{ transform: scaleX(0) }} }}
@media (prefers-reduced-motion: reduce) {{ .sobe, .abre {{ animation: none }} }}
</style>
<text class="titulo" x="0" y="18">{escape(titulo)}</text>
<text class="apoio" x="0" y="38">{escape(apoio)}</text>
{corpo}
</svg>
"""


def cartao_linguagens(repos, tema):
    linguagens = somar_linguagens(repos)
    cores = escolher_cores(linguagens, tema)
    ultimo = max(repos, key=lambda repo: repo["pushedAt"])
    quando = datetime.fromisoformat(ultimo["pushedAt"].replace("Z", "+00:00")).astimezone(BRASILIA)

    util = LARGURA - 2 * (len(linguagens) - 1)
    minimo = 3
    larguras = [max(minimo, parte * util) for _, parte in linguagens]
    larguras[0] -= sum(larguras) - util
    x, barra, lista = 0.0, [], []
    for i, ((nome, parte), largura, cor) in enumerate(zip(linguagens, larguras, cores)):
        barra.append(f'<rect x="{x:.1f}" y="56" width="{largura:.1f}" height="8" fill="{cor}"/>')
        x += largura + 2
        y = 88 + i * 20
        lista.append(
            f'<circle cx="5" cy="{y - 4}" r="5" fill="{cor}"/><text x="18" y="{y}">{escape(nome)}</text>'
            f'<text class="num" x="{LARGURA}" y="{y}" text-anchor="end">{percentual(parte)}</text>'
        )
    corpo = (
        f'<clipPath id="r"><rect x="0" y="56" width="{LARGURA}" height="8" rx="4"/></clipPath>'
        f'<g clip-path="url(#r)"><g class="abre">{"".join(barra)}</g></g>\n' + "\n".join(lista)
    )
    descricao = "Linguagens: " + ", ".join(f"{nome} {percentual(parte)}" for nome, parte in linguagens)
    apoio = f"Último push: {ultimo['name']}, {por_extenso(quando.date())}"
    return moldura(tema, "Linguagens", apoio, descricao, corpo)


def cartao_contribuicoes(calendario, hoje, tema):
    por_dia = {
        dia["date"]: dia["contributionCount"]
        for semana in calendario["weeks"]
        for dia in semana["contributionDays"]
    }
    inicio = hoje - timedelta(days=7 * SEMANAS - 1)
    valores = [
        sum(por_dia.get((inicio + timedelta(days=7 * s + d)).isoformat(), 0) for d in range(7))
        for s in range(SEMANAS)
    ]
    maior = max(valores)
    topo, base, largura = 72, 162, 18
    passo = (LARGURA - largura) / (SEMANAS - 1)
    partes = [f'<path d="M0 {base + .5}H{LARGURA}" stroke="{tema["eixo"]}"/>']
    rotulados = {SEMANAS - 1, valores.index(maior)} if maior else set()
    for i, valor in enumerate(valores):
        if not valor:
            continue
        x, h = i * passo, max(4, (base - topo) * valor / maior)
        y = base - h
        partes.append(
            f'<path class="sobe" style="animation-delay:{i * 40}ms" fill="{tema["cores"][0]}" '
            f'd="M{x:.1f} {base}V{y + 4:.1f}q0-4 4-4h{largura - 8}q4 0 4 4V{base}z"/>'
        )
        if i in rotulados:
            partes.append(f'<text class="num" x="{x + largura / 2:.1f}" y="{y - 6:.1f}" text-anchor="middle">{valor}</text>')
    partes.append(f'<text class="apoio" x="0" y="181">{por_extenso(inicio, False)}</text>')
    partes.append(f'<text class="apoio" x="{LARGURA}" y="181" text-anchor="end">{por_extenso(hoje, False)}</text>')
    total = calendario["totalContributions"]
    apoio = f"Por semana. {total} nos últimos 12 meses"
    descricao = f"Contribuições por semana, de {por_extenso(inicio)} a {por_extenso(hoje)}: " + ", ".join(map(str, valores))
    return moldura(tema, "Contribuições no GitHub", apoio, descricao, "\n".join(partes))


def main():
    login, saida = sys.argv[1], Path(sys.argv[2])
    usuario = consultar(login)
    # O repositório do perfil fica de fora: ele só contém este gerador.
    repos = [r for r in usuario["repositories"]["nodes"] if r["name"].lower() != login.lower() and r["languages"]["edges"]]
    if not repos:
        sys.exit("Nenhum projeto público com código.")
    hoje = datetime.now(BRASILIA).date()
    saida.mkdir(parents=True, exist_ok=True)
    for nome, tema in TEMAS.items():
        (saida / f"linguagens-{nome}.svg").write_text(cartao_linguagens(repos, tema), encoding="utf-8")
        calendario = usuario["contributionsCollection"]["contributionCalendar"]
        (saida / f"contribuicoes-{nome}.svg").write_text(cartao_contribuicoes(calendario, hoje, tema), encoding="utf-8")


if __name__ == "__main__":
    main()
