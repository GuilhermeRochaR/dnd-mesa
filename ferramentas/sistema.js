/* O que a interface tem de próprio do SISTEMA DE JOGO: Dungeons & Dragons, 5ª edição.
   O motor (interface.html) chama estas funções; cada mesa tem o seu sistema.js.
     cenaTopo(cena)            a frase da cena no topo (quando · local · clima)
     fichaHtml(f, cena)        a ficha no painel (f vem de sistema.py: ler_ficha)
     hudPartes(f)              os vitais resumidos no alto da cena (celular)
     lerRolagens(texto)        a saída do rolar.py -> rolagens
     NOMES_ROL, infoRolagem(r), pecasRolagem(r), classeDado(r, v, extra), formaDado(r, v), rotuloFace(r, v, extra),
     faceAleatoria(r, v, extra), resultadoRolagem(r)   como cada rolagem aparece e cai na mesa
   Ajudantes do motor: esc, attr, D (explicação do glossário), pontos, caixas, semPag. */

const SISTEMA = {
  mesa: "Mesa de D&D",
  campoTempo: "Dia e hora no jogo",
  rotuloTempo: "Quando",
  opcao1Solo: "se o teste for importante, gasto a Inspiração",
  opcao2Solo: "se ajudar, uso um recurso da classe",
  ocultarRotulo: "só as proficientes",
};

const semNada = t => !t || /^(nenhuma|não|nao|-|—)\b/i.test(t.trim());
const sinalN = n => (n >= 0 ? "+" + n : String(n));
const ABREV = { "Força": "FOR", "Destreza": "DES", "Constituição": "CON", "Inteligência": "INT", "Sabedoria": "SAB", "Carisma": "CAR" };

/* ---------------- cena ---------------- */
function cenaTopo(cena) {
  return [cena[SISTEMA.campoTempo], cena["Local"], cena["Clima e luz"]]
    .filter(Boolean).map(s => s.split(";")[0]).join(" · ");
}

/* ---------------- ficha ---------------- */
function barra(atual, max, classe) {
  const pct = max > 0 ? Math.max(0, Math.min(100, Math.round(100 * atual / max))) : 0;
  return `<div class="barra ${classe}"><span style="width:${pct}%"></span></div>`;
}

function marcasMorte(m) {
  const c = (n, cls) => Array.from({ length: 3 }, (_, i) => `<span class="${i < n ? cls : ""}"></span>`).join("");
  return `<div class="morte"${D("Salvaguarda contra a morte")}><small>contra a morte</small>
    <span class="bolas ok">${c(m.sucessos || 0, "on")}</span><span class="bolas ko">${c(m.falhas || 0, "on")}</span></div>`;
}

function fichaHtml(f, cena) {
  const cab = Object.fromEntries(f.cabecalho);
  const pv = f.pv;
  const caido = pv && pv.atual <= 0;
  const estados = [
    caido && `<span class="estado grave"${D("Caído")}>0 PV: inconsciente</span>`,
    f.inspiracao && `<span class="estado insp"${D("Inspiração")}>⭐ Inspiração</span>`,
    f.exaustao > 0 && `<span class="estado"${D("Exaustão")}>Exaustão ${f.exaustao}</span>`,
    ...(semNada(f.condicoes) ? [] : f.condicoes.split(/\s*[,;·]\s*/).filter(Boolean)
      .map(c => `<span class="estado cond"${D(c.replace(/\s*\(.*\)$/, ""))}>${esc(c)}</span>`)),
  ].filter(Boolean);
  const mg = f.magia || {};
  const temMagia = (mg.espacos || []).length || (mg.lista || []).length || (mg.cd && !semNada(mg.cd));
  const pericias = (f.pericias || []).filter(p => p["Perícia"]);
  return `
    <h2>${esc(f.nome)}</h2>
    <div class="sub">${[
      cab["Raça"] && `<span${D(cab["Raça"]) || D("Raça")}>${esc(cab["Raça"])}</span>`,
      cab["Classe"] && `<span${D(cab["Classe"]) || D("Classe")}>${esc(cab["Classe"])}</span>`,
      cab["Nível"] && `<span${D("Nível")}>nível ${esc(cab["Nível"])}</span>`].filter(Boolean).join(" · ")}</div>
    <div class="sub">${[cab["Antecedente"] && `<span${D(cab["Antecedente"]) || D("Antecedente")}>${esc(cab["Antecedente"])}</span>`,
      cab["Tendência"] && `<span${D("Tendência")}>${esc(cab["Tendência"])}</span>`,
      f.xp != null && `<span${D("Experiência")}>${f.xp} XP</span>`].filter(Boolean).join(" · ")}</div>

    <div class="bloco"><h3>Cena</h3><div class="cena-card">
      ${cena[SISTEMA.campoTempo] ? `<div><b>${SISTEMA.rotuloTempo}:</b> ${esc(cena[SISTEMA.campoTempo])}</div>` : ""}
      ${cena["Local"] ? `<div><b>Local:</b> ${esc(cena["Local"])}</div>` : ""}
      ${cena["Clima e luz"] ? `<div><b>Clima e luz:</b> ${esc(cena["Clima e luz"])}</div>` : ""}
    </div></div>

    <div class="bloco"><h3>Vitais</h3>
      ${estados.length ? `<div class="estados">${estados.join("")}</div>` : ""}
      <div class="topo-vital">
        ${f.ca != null ? `<div class="escudo-ca" data-k="ca" data-v="${f.ca}"${D("Classe de Armadura")}><small>CA</small><b>${f.ca}</b></div>` : ""}
        ${pv ? `<div class="vital" data-k="pv" data-v="${pv.atual}/${pv.max}/${f.pv_temp || 0}"${D("Pontos de Vida")}><div class="trilha"><span class="rot">Pontos de Vida</span>
          <span class="num">${pv.atual} de ${pv.max}${f.pv_temp ? ` <em class="temp">+${f.pv_temp}</em>` : ""}</span></div>${barra(pv.atual, pv.max, "pv")}
          ${caido ? marcasMorte(f.morte || {}) : ""}</div>` : ""}
      </div>
      <div class="derivados">${[
        f.iniciativa && `<span${D("Iniciativa")}>Iniciativa <b>${esc(f.iniciativa)}</b></span>`,
        f.deslocamento && `<span${D("Deslocamento")}>Deslocamento <b>${esc(f.deslocamento)}</b></span>`,
        f.proficiencia != null && `<span${D("Bônus de Proficiência")}>Proficiência <b>${sinalN(f.proficiencia)}</b></span>`,
        f.percepcao_passiva != null && `<span${D("Percepção passiva")}>Percepção passiva <b>${f.percepcao_passiva}</b></span>`,
        f.dados_vida && `<span${D("Dados de Vida")}>Dados de Vida <b>${esc(f.dados_vida)}</b></span>`,
        f.dinheiro && `<span${D("Peças de ouro")}>Dinheiro <b>${esc(f.dinheiro)}</b></span>`].filter(Boolean).join("")}</div>
    </div>

    ${(f.atributos || []).length ? `<div class="bloco"><h3${D("Valores de habilidade")}>Atributos</h3>
      <div class="caracs">${f.atributos.map(x => `<div class="caracq" data-k="a:${x.nome}" data-v="${x.valor}"${D(x.nome)}>
        <span class="n">${ABREV[x.nome] || esc(x.nome)}</span><b>${sinalN(x.mod)}</b><small>${x.valor}</small>
        <em class="salv ${x.prof ? "prof" : ""}"${D("Salvaguarda")}>salv. ${sinalN(x.salv)}</em></div>`).join("")}</div>
      <div class="dica-frac">teste: d20 + modificador · vantagem: 2d20, fica o maior</div></div>` : ""}

    ${(f.ataques || []).length ? `<div class="bloco"><h3${D("Ataque")}>Ataques</h3>${f.ataques.map(a =>
      `<div class="arma" data-k="arma:${attr(a["Arma"] || "")}" data-v="${attr(Object.values(a).join("|"))}">
        <div><b${D(a["Arma"] || "")}>${esc(a["Arma"] || "")}</b> <span class="bonus">${esc(a["Ataque"] || "")}</span></div>
        <div class="suave">${[a["Dano"] && `dano <b class="dano">${esc(a["Dano"])}</b>${a["Tipo"] ? " " + esc(a["Tipo"]) : ""}`,
          a["Propriedades"] && esc(a["Propriedades"])].filter(Boolean).join(" · ")}</div></div>`).join("")}
      <div class="dica-frac"${D("Acerto crítico")}>20 natural = crítico (dados de dano em dobro) · 1 natural erra</div></div>` : ""}

    ${temMagia ? `<div class="bloco"><h3${D("Conjuração")}>Magia</h3>
      <div class="derivados">${[!semNada(mg.atributo) && `<span>${esc(mg.atributo)}</span>`,
        !semNada(mg.cd) && `<span${D("CD de resistência de magia")}>CD <b>${esc(mg.cd)}</b></span>`,
        !semNada(mg.ataque) && `<span${D("Ataque mágico")}>Ataque <b>${esc(mg.ataque)}</b></span>`].filter(Boolean).join("")}</div>
      ${(mg.espacos || []).length ? `<div class="espacos"${D("Espaços de magia")}>${mg.espacos.map(e =>
        `<div class="esp" data-k="esp:${e.nivel}" data-v="${e.atual}/${e.max}"><small>${e.nivel}º</small>${Array.from({ length: e.max }, (_, i) =>
          `<span class="${i < e.atual ? "on" : ""}"></span>`).join("")}</div>`).join("")}</div>` : ""}
      ${(mg.lista || []).filter(x => x["Magia"]).map(x => `<div class="magia"${D(x["Magia"], x["Notas"] || "")}><b>${esc(x["Magia"])}</b>
        <span class="suave">${/^0|truque/i.test(x["Nível"] || "") ? "truque" : esc((x["Nível"] || "") + (/^\d+$/.test(x["Nível"] || "") ? "º" : ""))}${x["Notas"] ? " · " + esc(x["Notas"]) : ""}</span></div>`).join("")}
    </div>` : ""}

    ${pericias.length ? `<div class="bloco ${ocultarZeros ? "oculta-zero" : ""}" id="blocoHab"><h3${D("Perícias")}>Perícias
      <span class="alternar" id="altZeros">${ocultarZeros ? "mostrar todas" : SISTEMA.ocultarRotulo}</span></h3>
      <div class="pericias">${pericias.map(p => {
        const prof = (p["Prof"] || "").trim();
        return `<div class="carac pericia ${prof ? "prof" : "zero"}" data-k="p:${attr(p["Perícia"])}" data-v="${attr(p["Bônus"] || "")}"${D(p["Perícia"])}>
          <span>${prof ? `<i class="marca">${prof === "E" ? "◆" : "●"}</i>` : ""}${esc(p["Perícia"])} <small>${esc(p["Atributo"] || "")}</small></span><b>${esc(p["Bônus"] || "")}</b></div>`;
      }).join("")}</div></div>` : ""}

    ${(f.caracteristicas || []).length ? `<div class="bloco"><h3${D("Características de classe")}>Características</h3>
      ${f.caracteristicas.map(c => {
        const nome = c["Característica"] || Object.values(c)[0] || "";
        return `<div class="hab"${D(nome, c["Efeito"] || "")}><div><b>${esc(nome)}</b> <span class="suave">${esc(c["Origem"] || "")}</span></div>
          ${c["Efeito"] ? `<div class="efeito">${esc(c["Efeito"])}</div>` : ""}</div>`;
      }).join("")}</div>` : ""}

    ${Object.entries(f.extras || {}).map(([k, v]) => `<div class="bloco"><details><summary>${esc(k)}</summary><div class="txt">${esc(v)}</div></details></div>`).join("")}
  `;
}

/* vitais resumidos no alto da cena (celular): [classe, html, valor que, se mudar, pisca] */
function hudPartes(f) {
  const pv = f.pv;
  const esp = ((f.magia || {}).espacos || []).filter(e => e.max);
  return [
    pv && ["h-pv" + (pv.atual < pv.max ? " h-ferido" : ""), `PV <b>${pv.atual}</b>/${pv.max}${f.pv_temp ? ` +${f.pv_temp}` : ""}`, pv.atual + "/" + f.pv_temp],
    f.ca != null && ["h-def", `CA <b>${f.ca}</b>`, f.ca],
    esp.length && ["h-pm", `Magia <b>${esp.map(e => e.atual).join("·")}</b>`, esp.map(e => e.atual).join(".")],
    f.inspiracao && ["h-estado", "<b>⭐</b>", "insp"],
    pv && pv.atual <= 0 && ["h-estado h-ferido", `<b>Caído</b> ${(f.morte || {}).sucessos || 0}✓ ${(f.morte || {}).falhas || 0}✗`,
      `${(f.morte || {}).sucessos}${(f.morte || {}).falhas}`],
    !semNada(f.condicoes) && ["h-estado", `<b>${esc(f.condicoes)}</b>`, f.condicoes],
  ];
}

/* ---------------- dados: lê a saída do rolar.py (d20) ---------------- */
const CAB_ROL = /^(SALVAGUARDA CONTRA A MORTE|TESTE|SALVAGUARDA|ATAQUE|DANO|INICIATIVA|ATRIBUTOS|ROLAGEM)\b\s*(.*)$/;
const TIPO = { "SALVAGUARDA CONTRA A MORTE": "MORTE" };

function lerRolagens(texto) {
  const rols = []; let r = null;
  for (const bruta of texto.replace(/\r/g, "").split("\n")) {
    const l = bruta.trim().replace(/^🎲\s*/, ""); let m;
    if ((m = l.match(CAB_ROL))) {
      const partes = m[2].split(/\s+—\s+/);
      r = { tipo: TIPO[m[1]] || m[1], cab: (partes[0] || "").trim(), motivo: partes.slice(1).join(" — ").trim(), d20: [],
            mod: null, nat: null, total: null, res: "", avisos: [], grupos: [], cd: null, ca: null, modo: "", fixo: null, soma: null };
      let x;
      if ((x = r.cab.match(/CD (\d+)/))) r.cd = +x[1];
      if ((x = r.cab.match(/CA (\d+)/))) r.ca = +x[1];
      if (/· vantagem/.test(r.cab)) r.modo = "vantagem";
      if (/· desvantagem/.test(r.cab)) r.modo = "desvantagem";
      rols.push(r); continue;
    }
    if (!r) continue;
    if ((m = l.match(/^d20:\s*(\[[\d,\s]*\])/))) r.d20 = JSON.parse(m[1]);
    else if ((m = l.match(/^Resultado:\s*(\d+)\s*([+-]\d+)\s*=\s*(-?\d+)/))) { r.nat = +m[1]; r.mod = +m[2]; r.total = +m[3]; }
    else if ((m = l.match(/^(Dano|Soma):\s*(-?\d+)\s*([+-]\d+)\s*=\s*(-?\d+)/))) { r.soma = +m[2]; r.fixo = +m[3]; r.dano = +m[4]; }
    else if ((m = l.match(/^(-?)(\d+)d(\d+):\s*(\[[\d,\s]*\])$/))) r.grupos.push({ rot: `${m[1]}${m[2]}d${m[3]}`, vals: JSON.parse(m[4]), lados: +m[3] });
    else if ((m = l.match(/^Aviso:\s*(.*)$/))) r.avisos.push(m[1]);
    else if ((m = l.match(/^=>\s*(.*)$/))) r.res = m[1];
  }
  return rols.filter(x => x.res || x.d20.length || x.grupos.length);
}

const NOMES_ROL = { TESTE: "Teste", SALVAGUARDA: "Salvaguarda", ATAQUE: "Ataque", DANO: "Dano", MORTE: "Contra a morte",
  INICIATIVA: "Iniciativa", ATRIBUTOS: "Atributos", ROLAGEM: "Rolagem" };

function infoRolagem(r) {
  const base = r.cab.replace(/ · (CD|contra CA|dano|vantagem|desvantagem).*$/, "");
  const modo = r.modo && (r.modo === "vantagem" ? "vantagem: fica o maior d20" : "desvantagem: fica o menor d20");
  if (r.tipo === "TESTE" || r.tipo === "SALVAGUARDA") return [base, r.cd != null && `passa com ${r.cd} ou mais`, modo, ...r.avisos];
  if (r.tipo === "ATAQUE") return [base, r.ca != null && `acerta com ${r.ca} ou mais`, modo, ...r.avisos];
  if (r.tipo === "MORTE") return ["d20 sem modificador", "10 ou mais: sucesso · 1: duas falhas · 20: levanta"];
  if (r.tipo === "INICIATIVA") return ["d20 + Destreza"];
  if (r.tipo === "ATRIBUTOS") return ["4d6 seis vezes, descarta o menor de cada"];
  return [r.cab];
}

function pecasRolagem(r) {
  const p = [];
  if (r.tipo === "ATRIBUTOS") {
    r.grupos.forEach((g, i) => {
      if (i) p.push({ quebra: true });
      const menor = g.vals.indexOf(Math.min(...g.vals));
      g.vals.forEach((n, j) => p.push({ v: { k: "d", n, lados: 6, desc: j === menor } }));
      p.push({ sep: `= ${g.vals.reduce((a, b) => a + b, 0) - g.vals[menor]}` });
    });
    return p;
  }
  if (r.d20.length) {
    let usado = r.d20.indexOf(r.nat != null ? r.nat : r.d20[0]);
    if (usado < 0) usado = 0;
    r.d20.forEach((n, i) => p.push({ v: { k: "d", n, lados: 20, desc: r.d20.length > 1 && i !== usado, usado: i === usado } }));
    if (r.mod != null) p.push({ sep: `${r.mod >= 0 ? "+" : "−"} ${Math.abs(r.mod)} = ${r.total}` });
  }
  if (r.grupos.length) {
    if (r.d20.length) p.push({ quebra: true }, { sep: "dano", rotulo: true });
    for (const g of r.grupos) {
      if (r.grupos.length > 1 || !r.d20.length) p.push({ sep: g.rot });
      g.vals.forEach(n => p.push({ v: { k: "d", n, lados: g.lados || 6, dano: true } }));
    }
    if (r.fixo != null) p.push({ sep: `${r.fixo >= 0 ? "+" : "−"} ${Math.abs(r.fixo)} = ${r.dano}` });
  }
  if (!p.length) p.push({ v: { k: "d", n: "–", lados: 20 } });
  return p;
}

function nivelRol(r) {
  const t = r.res || "";
  if (/CRÍTICO|20 NATURAL/.test(t)) return "critico";
  if (/^ERROU \(1 natural|^FALHA DUPLA/.test(t)) return "desastre";
  if (/^(SUCESSO|ACERTOU)/.test(t)) return "sucesso";
  if (/^(FALHA|ERROU)/.test(t)) return "fracasso";
  return "neutro";
}
function formaDado(r, v) {
  if (!v || typeof v !== "object") return "";
  return `lados${[3, 4, 6, 8, 10, 12, 20].includes(v.lados) ? v.lados : "x"}`;
}
function classeDado(r, v) {
  if (!v || typeof v !== "object") return "neutro";
  const forma = formaDado(r, v);
  if (v.desc) return `${forma} neutro desc`;
  if (v.dano) return `${forma} neutro dano`;
  if (["ROLAGEM", "INICIATIVA", "ATRIBUTOS", "DANO"].includes(r.tipo)) return `${forma} neutro`;
  const n = nivelRol(r);
  if (n === "desastre") return `${forma} um`;
  if (n === "critico") return `${forma} suc dez`;
  return `${forma} ${n === "sucesso" ? "suc" : n === "fracasso" ? "falhou" : "neutro"}`;
}
function rotuloFace(r, v) { return v && typeof v === "object" ? String(v.n) : String(v); }
function faceAleatoria(r, v) { return String(1 + Math.floor(Math.random() * ((v && v.lados) || 20))); }

function resultadoRolagem(r) {
  const t = r.res || "";
  let m;
  if (r.tipo === "ROLAGEM") return { cls: "neutro", txt: `= ${t}`, sub: "" };
  if (r.tipo === "ATRIBUTOS") return { cls: "neutro", txt: t, sub: "distribua entre as seis habilidades" };
  if (r.tipo === "INICIATIVA") return { cls: "neutro", txt: t.replace("INICIATIVA", "Iniciativa"), sub: "maior age primeiro" };
  if ((m = t.match(/^DANO (\d+)/))) return { cls: "neutro", txt: `${m[1]} de dano`, sub: /crítico/.test(r.cab) ? "crítico: dados em dobro" : "" };
  if (r.tipo === "MORTE") {
    if (/^20 NATURAL/.test(t)) return { cls: "sucesso brilho", txt: "20 natural!", sub: "recupera 1 PV e acorda" };
    if (/^FALHA DUPLA/.test(t)) return { cls: "critica", txt: "Duas falhas", sub: "1 natural" };
    if (/^SUCESSO/.test(t)) return { cls: "sucesso", txt: "Sucesso", sub: "três sucessos: estável" };
    return { cls: "falha", txt: "Falha", sub: "três falhas: morte" };
  }
  if ((m = t.match(/^ACERTO CRÍTICO \((.*)\)/))) return { cls: "sucesso brilho", txt: "Acerto crítico!", sub: m[1] };
  if (/^ERROU \(1 natural/.test(t)) return { cls: "critica", txt: "Errou", sub: "1 natural: erra sempre" };
  if ((m = t.match(/^ACERTOU \((.*)\)/))) return { cls: "sucesso", txt: "Acertou", sub: m[1] };
  if ((m = t.match(/^ERROU \((.*)\)/))) return { cls: "falha", txt: "Errou", sub: m[1] };
  if ((m = t.match(/^SUCESSO \((.*)\)/))) return { cls: "sucesso", txt: "Sucesso", sub: m[1] };
  if ((m = t.match(/^FALHA \((.*)\)/))) return { cls: "falha", txt: "Falha", sub: m[1] };
  if ((m = t.match(/^TOTAL (\d+)(.*)$/))) return { cls: "neutro", txt: `Total ${m[1]}`, sub: m[2].replace(/[()]/g, "").trim() };
  return { cls: "neutro", txt: t, sub: "" };
}
