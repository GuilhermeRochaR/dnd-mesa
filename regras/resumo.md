# Resumo das regras — D&D 5ª edição (Livro do Jogador)

Páginas = marcadores `=== PÁGINA N ===` de `regras/livro.txt` (Livro do Jogador). "GM p." = `regras/livro-mestre.txt`
(Guia do Mestre); "MM p." = `regras/livro-monstros.txt` (Manual dos Monstros). Na dúvida, leia a página.

## Testes (cap. 7, p. 174-180)
- **d20 + modificador** (+ proficiência se for perícia/salvaguarda proficiente) contra a **CD**; igual ou maior passa.
- CDs: **5** muito fácil · **10** fácil · **15** média · **20** difícil · **25** muito difícil · **30** quase impossível.
- **Vantagem**: 2d20, fica o maior; **desvantagem**: o menor; juntas se anulam; não acumulam (p. 174).
- Em testes e salvaguardas, 20 e 1 naturais **não** são automáticos (só em ataques e contra a morte).
- **Modificador** = (valor − 10) ÷ 2 arredondado para baixo. **Proficiência**: +2 (níveis 1-4), +3 (5-8), +4 (9-12),
  +5 (13-16), +6 (17-20).
- **Testes resistidos** (p. 175): os dois rolam; maior vence; empate mantém a situação. **Passivo** (p. 176): 10 + bônus.
- **Trabalhando juntos**: quem ajuda dá vantagem (ação Ajudar). **Testes em grupo**: metade ou mais passa = o grupo passa.
- Perícias (habilidade): Atletismo (For); Acrobacia, Furtividade, Prestidigitação (Des); Arcanismo, História,
  Investigação, Natureza, Religião (Int); Adestrar Animais, Intuição, Medicina, Percepção, Sobrevivência (Sab);
  Atuação, Enganação, Intimidação, Persuasão (Car).

## Criação (cap. 1, p. 11-15)
1. Raça (cap. 2) → 2. Classe (cap. 3) → 3. Valores: 4d6 descartando o menor ×6 (`rolar.py atributos`), ou
   15/14/13/12/10/8, ou 27 pontos (8 = 0, 9 = 1 ... 13 = 5, 14 = 7, 15 = 9) → 4. Descrição, tendência, personalidade e
   antecedente (cap. 4) → 5. Equipamento inicial (classe + antecedente) → PV = máximo do Dado de Vida + Con; CA.
- Capacidade de carga = Força × 7,5 kg (p. 176).

| Raça (p.) | Bônus | Desloc. | Destaques |
|---|---|---|---|
| Anão (17) | Con +2; Colina Sab +1 (+1 PV/nível); Montanha For +2 (armaduras médias) | 7,5 m | visão no escuro, resistência a veneno |
| Elfo (20) | Des +2; Alto Int +1 (truque de mago); Floresta Sab +1 (10,5 m); Drow Car +1 | 9 m | Percepção, transe, Ancestral Feérico |
| Halfling (25) | Des +2; Pés-Leves Car +1; Robusto Con +1 | 7,5 m | Sortudo (rola de novo o 1), Bravura |
| Humano (28) | +1 em todos | 9 m | um idioma extra |
| Draconato (31) | For +2, Car +1 | 9 m | arma de sopro 2d6, resistência pelo ancestral |
| Gnomo (34) | Int +2; Floresta Des +1; Rochas Con +1 | 7,5 m | Esperteza Gnômica (vantagem contra magia mental) |
| Meio-Elfo (37) | Car +2, +1 em dois | 9 m | 2 perícias extras, visão no escuro |
| Meio-Orc (39) | For +2, Con +1 | 9 m | Intimidação, Resistência Implacável, Ataques Selvagens |
| Tiefling (41) | Int +1, Car +2 | 9 m | resistência a fogo, Taumaturgia |

| Classe (p.) | DV | Habilidade-chave | Salvaguardas | Nível 1 |
|---|---|---|---|---|
| Bárbaro (45) | d12 | For | For, Con | Fúria, Defesa sem Armadura (10 + Des + Con) |
| Bardo (50) | d8 | Car | Des, Car | 2 truques, 4 magias, 2 espaços; Inspiração de Bardo d6 |
| Bruxo (55) | d8 | Car | Sab, Car | patrono, 2 truques, 2 magias, 1 espaço (volta no descanso curto) |
| Clérigo (62) | d8 | Sab | Sab, Car | 3 truques, prepara Sab + nível, 2 espaços; Domínio Divino |
| Druida (70) | d8 | Sab | Int, Sab | 2 truques, prepara Sab + nível, 2 espaços; Druídico |
| Feiticeiro (76) | d6 | Car | Con, Car | 4 truques, 2 magias, 2 espaços; Origem de Feitiçaria |
| Guerreiro (82) | d10 | For ou Des | For, Con | Estilo de Luta, Retomar o Fôlego (1d10 + nível) |
| Ladino (88) | d8 | Des | Des, Int | 4 perícias, Especialização, Ataque Furtivo 1d6, Gíria de Ladrão |
| Mago (93) | d6 | Int | Int, Sab | 3 truques, grimório com 6, prepara Int + nível, 2 espaços; Recuperação Arcana |
| Monge (101) | d8 | Des, Sab | For, Des | Defesa sem Armadura (10 + Des + Sab), Artes Marciais d4 |
| Paladino (107) | d10 | For, Car | Sab, Car | Sentido Divino, Cura pelas Mãos (5 × nível) |
| Patrulheiro (114) | d10 | Des, Sab | For, Des | Inimigo Favorito, Explorador Natural |

Antecedentes (p. 126-141): Acólito, Artesão de Guilda, Artista, Charlatão, Criminoso, Eremita, Forasteiro, Herói do
Povo, Marinheiro, Nobre, Órfão, Sábio, Soldado (2 perícias, característica, equipamento e po).

## Evolução (p. 14)
| Nível | XP | Prof. | | Nível | XP | Prof. |
|---|---|---|---|---|---|---|
| 1 | 0 | +2 | | 6 | 14.000 | +3 |
| 2 | 300 | +2 | | 7 | 23.000 | +3 |
| 3 | 900 | +2 | | 8 | 34.000 | +3 |
| 4 | 2.700 | +2 | | 9 | 48.000 | +4 |
| 5 | 6.500 | +3 | | 10 | 64.000 | +4 |
Ao subir: +1 Dado de Vida (rolado ou a média arredondada para cima, + Con); nos níveis 4, 8, 12, 16 e 19 da classe,
+2 num valor ou +1 em dois (máx. 20) ou um talento (p. 166). Multiclasse: p. 164.

## Combate (cap. 9, p. 190-198)
- Surpresa → posições → **Iniciativa** (d20 + Des) → rodadas de 6 s.
- Turno: **movimento** (dá para dividir) + **ação** (Atacar, Conjurar, Disparada, Desengajar, Esquivar, Ajudar,
  Esconder, Preparar, Procurar, Usar Objeto, p. 193) + talvez **ação bônus**; uma **reação** por rodada.
- **Ataque** (p. 194-197): d20 + mod (For corpo a corpo; Des à distância; acuidade: o maior) + proficiência contra a CA.
  **20 natural = crítico** (dados de dano em dobro); **1 natural erra**. Atacar à distância com inimigo adjacente ou
  além do alcance normal: desvantagem. Atacar quem não te vê: vantagem.
- **Ataque de oportunidade** (p. 196): sair do alcance de um inimigo sem Desengajar. **Duas armas**: ação bônus com a
  arma leve da outra mão, sem o modificador no dano.
- **Agarrar / Empurrar** (p. 196): Atletismo contra Atletismo ou Acrobacia do alvo.
- **Cobertura** (p. 197): meia +2 CA e Des; três quartos +5; total: não é alvo.
- **Dano e cura** (p. 197-199): resistência = metade; vulnerabilidade = dobro. **0 PV**: inconsciente;
  **morte instantânea** se o dano excedente ≥ PV máximos; **salvaguardas contra a morte** (10+ sucesso; 3 sucessos
  estável, 3 falhas morte; 1 = duas falhas; 20 = 1 PV); dano com 0 PV = uma falha (crítico, duas). Estabilizar:
  Medicina CD 10. Nocautear em vez de matar: ao reduzir a 0 com ataque corpo a corpo. PV temporários não somam (p. 199).
- **Descanso** (p. 187): curto ≥ 1 h (gasta Dados de Vida + Con); longo 8 h, 1 por 24 h (todos os PV, metade dos DV).

## Armaduras (p. 145-146)
| Armadura | CA | Obs. |
|---|---|---|
| Acolchoada / Couro / Couro batido | 11 / 11 / 12 + Des | leves (acolchoada: desv. Furtividade) |
| Gibão de peles / Camisão de malha / Brunea / Peitoral / Meia-armadura | 12 / 13 / 14 / 14 / 15 + Des (máx. 2) | médias (brunea e meia: desv. Furtividade) |
| Cota de anéis / Cota de malha / Cota de talas / Placas | 14 / 16 / 17 / 18 | pesadas (malha For 13; talas e placas For 15; desv. Furtividade) |
| Escudo | +2 | |

## Armas mais comuns (p. 148-149)
Adaga 1d4 perf. (acuidade, leve, arremesso 6/18) · Azagaia 1d6 perf. (arremesso 9/36) · Bordão 1d6 conc. (versátil 1d8) ·
Maça 1d6 conc. · Machadinha 1d6 cort. (leve, arremesso) · Lança 1d6 perf. (arremesso, versátil 1d8) · Besta leve 1d8
perf. (24/96, recarga) · Arco curto 1d6 perf. (24/96) · Espada curta 1d6 perf. (acuidade, leve) · Cimitarra 1d6 cort.
(acuidade, leve) · Rapieira 1d8 perf. (acuidade) · Espada longa 1d8 cort. (versátil 1d10) · Machado de batalha 1d8
cort. (versátil 1d10) · Martelo de guerra 1d8 conc. (versátil 1d10) · Machado grande 1d12 cort. (pesada, duas mãos) ·
Espada grande 2d6 cort. (pesada, duas mãos) · Arco longo 1d8 perf. (45/180, pesada).

## Magia (cap. 10, p. 202-204)
- Espaços de magia por nível na tabela da classe; truques à vontade; conjurar em nível maior aumenta o efeito.
- **CD de magia** = 8 + proficiência + mod; **ataque mágico** = proficiência + mod.
- **Concentração**: uma por vez; dano → salvaguarda de Con CD 10 ou metade do dano (o maior).
- **Rituais**: +10 minutos, sem espaço. Componentes V, S, M (foco ou bolsa de componentes substituem os sem custo).
- Listas por classe: p. 208-214. Descrições em ordem alfabética: p. 215-289.

## Condições (apêndice A, p. 290-292)
Agarrado · Amedrontado · Atordoado · Caído · Cego · Enfeitiçado · Envenenado · Exaustão (6 níveis) · Impedido ·
Incapacitado · Inconsciente · Invisível · Paralisado · Petrificado · Surdo.

## Para o Mestre
- Montar encontro (GM p. 82-83): some o limite de XP dos personagens (fácil/médio/difícil/mortal), some o XP dos
  monstros e aplique o multiplicador pela quantidade (×1,5 para 2; ×2 para 3-6...). XP por Nível de Desafio: GM p. 277.
- Encontros aleatórios: GM p. 86-119. Armadilhas: GM p. 121. Tesouro: GM p. 133-150. Itens mágicos de A a Z: GM p. 151+.
  Doenças, venenos e loucura: GM p. 258-262. Monstros: MM (ordem alfabética; regras das fichas MM p. 6-11).
