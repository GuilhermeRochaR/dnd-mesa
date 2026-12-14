# Mesa de D&D com o Claude Code

O Claude é o Mestre (o Narrador); você joga pelo terminal ou pela interface gráfica. A campanha fica salva nos arquivos desta pasta,
então dá pra parar e continuar em qualquer dia.

## Instalação fácil (Windows): o instalador

1. Baixe o **[DnDMesa-Instalador.exe](../../releases/download/instalador/DnDMesa-Instalador.exe)**
   (na página do repositório: *Releases* → *Instalador da mesa*).
2. Rode o instalador. O Windows pode avisar "O Windows protegeu o computador" (o instalador não tem assinatura
   digital): clique em **Mais informações → Executar assim mesmo**.
3. No assistente:
   - **Modelos de IA local** (voz do Narrador e microfone): marque para baixar agora, ou deixe para depois.
     Dá para baixar a qualquer hora pela engrenagem **⚙ → Modelos de IA local** da mesa.
   - **Livro de regras**: indique o seu `livro.pdf` e, se tiver, o `livro.txt` (o livro não vem junto: tem direitos autorais).
4. Uma janela azul instala sozinha o que faltar: Python 3.12, Git, Claude Code e os pacotes.
5. No fim, deixe marcado **"Entrar na conta do Claude"**: entre com a sua conta, confie na pasta e digite `/exit`.
   (Sem assinatura do Claude? Use uma chave da DeepSeek: ⚙ → Narrador → DeepSeek.)
6. Para jogar: atalho **D&D** (Menu Iniciar ou Área de Trabalho).

**Atualizações automáticas:** toda vez que você abre a mesa pelo atalho, ela procura uma versão nova no GitHub
e se atualiza sozinha. A sua campanha, as fichas, o livro, as vozes dos PNJs e as configurações nunca são tocados.

## Para quem desenvolve: publicar atualizações

Esta pasta é o repositório. A atualização automática **não roda aqui** (só nas cópias instaladas, que têm a pasta `.instalacao/`).
- Mudou algo? Faça o commit e o *Push* no **GitHub Desktop**. Pronto: quem instalou recebe na próxima vez que abrir a mesa.
- Nunca vão para o GitHub (veja `.gitignore`): `campanha/`, fichas, `livro.pdf`/`livro.txt`, `vozes.json`,
  `config-interface.json`, `regras-da-casa.md`, músicas e o ambiente do Chatterbox.
- Gerar o instalador de novo (só se mudar a pasta `instalador/`; não precisa a cada atualização):
  `py -3.12 instalador/compilar.py --publicar` (precisa do Inno Setup 6 e do GitHub CLI logado: `gh auth login`).
- **Motor compartilhado:** as mesas de Vampiro, Lobisomem, Chamado de Cthulhu, Mighty Blade e D&D usam o mesmo motor (interface, grupo,
  voz, trilha, notas, itens, combate, atualização, testes). O que é próprio de D&D fica em `ferramentas/sistema.py`,
  `sistema.js`, `sistema.css`, `glossario.js`, `rolar.py`, `criar-ficha.html`, `CLAUDE.md`, `regras/`, `modelos/`,
  `personagens/ficha-modelo.md` e `testes/sistema_teste.py`. Para mudar o motor, mude numa mesa e, na pasta `RPG`,
  rode `py -3.12 sincronizar_motor.py --de DnD` (copia para as outras); depois `Testar.bat` em cada uma.

## Instalação manual (Windows, uma vez só)

0. **Os livros** — copie o PDF do *Livro do Jogador* (D&D 5ª edição) para `regras/` com o nome `livro.pdf` (e, se tiver, o Guia do Mestre como `livro-mestre.pdf` e o Manual dos Monstros como `livro-monstros.pdf`).
   Se não tiver o `regras/livro.txt`, a mesa gera um a partir do PDF na primeira abertura. As tabelas que no livro são
   de armas e armaduras estão também em `regras/resumo.md`, e o Mestre
   lê as outras direto do PDF.

1. **Python 3.12** — baixe em python.org (versão 3.12, não a 3.13: o Kokoro ainda não instala nela).
   Na instalação, marque "Add python.exe to PATH". Teste no terminal: `py -3.12 --version`
2. **Voz (Kokoro)** — no terminal:
   ```
   py -3.12 -m pip install kokoro soundfile sounddevice
   ```
   Na primeira vez que falar, ele baixa o modelo de voz (~330 MB) da internet. Depois disso funciona offline.
   Roda bem no processador. (Opcional, pra usar a RTX 5060: instale o PyTorch com CUDA 12.8:
   `py -3.12 -m pip install torch --index-url https://download.pytorch.org/whl/cu128`)
3. **Teste as ferramentas** dentro desta pasta:
   ```
   py -3.12 ferramentas/rolar.py teste 5 --cd 15 --motivo "teste"
   py -3.12 ferramentas/rolar.py ataque 5 --ca 13 --dano "1d8+3" --motivo "espada longa"
   py -3.12 ferramentas/falar.py --teste
   ```
   A primeira fala demora (baixa o modelo); as seguintes levam alguns segundos para gerar.
   Se o comando `py -3.12` não funcionar no seu PC, troque por `python` no `CLAUDE.md`.
4. **Claude Code** — instale seguindo docs.claude.com (Claude Code) e entre com a sua conta do Claude.

## Jeito mais fácil: o atalho "D&D" (Iniciar.bat)

Tudo se faz pela janela da mesa, com botões no topo:
- **Campanha**: começar uma campanha nova (a atual fica guardada em `campanhas-salvas/`, com as fichas) ou
  carregar uma guardada. Numa campanha nova, o Mestre já começa a Sessão Zero.
- **Personagem**: **Criar um personagem novo** abre o assistente de personagem passo a passo; no fim, **Enviar para a mesa** e
  a ficha aparece sozinha. Também dá para escolher uma ficha que já existe.
- **Jogar em grupo**: abre a mesa para os amigos na hora, sem fechar nada (veja abaixo).
- **⚙ Configurações**: Narrador (Claude ou DeepSeek), **Voz do Narrador** e **Microfone**. Os dois começam
  **desligados**; ligue ali quando quiser (precisam dos modelos de IA local, que se baixam na mesma janela).

Ao abrir, a mesa pergunta **qual campanha jogar**: as solo e as em grupo aparecem separadas, com o resumo de onde a história parou
e o personagem que você usava. Dá para começar uma campanha nova, solo ou em grupo, ali mesmo.
Crônica em grupo só anda com pelo menos mais um jogador da campanha na mesa.

**Use sempre o atalho "D&D" (`Iniciar.bat`)**: ele procura atualização antes de abrir a mesa.
(`Interface.bat` abre a mesa sem procurar atualização; `Grupo.bat` abre direto a mesa em grupo.)

## Jogar em grupo pela internet

Um de vocês é o **anfitrião**: o Claude roda no PC dele, e o uso sai da conta dele. Os amigos só precisam de um navegador
(celular também).

1. Abra a mesa e clique em **Jogar em grupo** (ou dê dois cliques em `Grupo.bat`). Você vira o anfitrião (★).
2. Clique em **Convidar**. Na primeira vez, clique em **Instalar e criar o link**: a mesa instala sozinha o cloudflared
   (programinha gratuito do Cloudflare que cria o link sem mexer no roteador; o Windows pode pedir permissão).
3. **Copiar convite** e mande para os amigos. O link do convite já leva a senha: quem abre por ele só digita o nome.
   O link muda a cada abertura; a senha fica a mesma (⚙).
4. Cada amigo entra e escolhe ou **cria o personagem** (botão Personagem → Criar um personagem novo
   → Enviar para a mesa). Você também cria o seu.
   - **No celular** a mesa tem uma barra embaixo (**Cena · Ficha · Notas · Dúvidas**), os vitais (Pontos de Vida, CA,
     espaços de magia e condições) sempre à vista no alto da cena e o menu **☰** (Personagem, tamanho do texto, manter a tela acesa, vibrar).
     Um toque num termo sublinhado ou num item da ficha mostra a explicação. No celular, Enter quebra a linha e o botão envia.
5. **Campanha nova juntos:** botão **Campanha → Começar uma campanha nova** (a atual fica guardada). A tela de todos
   recarrega; cada um cria o personagem e você clica em **Começar a Sessão Zero**. O Mestre combina com o grupo
   o mundo, a aventura de partida, o tom e os limites, e dá a cada um um motivo para entrar na história.
6. **Rodadas:** cada um declara a ação do personagem. Quando todos declararem, a rodada fecha sozinha em 3 segundos
   (o anfitrião também pode fechar antes). O Narrador responde a todos de uma vez. Dá para mudar ou retirar a ação até a rodada fechar.
   - **🔒 Ação privada:** só você e o Narrador veem. Ele responde em privado o que só o seu personagem percebe.
   - **Conversa da mesa:** papo entre os jogadores, fora do jogo. O Narrador não lê.
   - **⭐ Uso Inspiração / 🔥 Uso recurso de classe:** marque junto com a ação. Se ela pedir um
     teste, o Mestre já rola com isso, sem gastar uma rodada só para perguntar (também funciona no modo solo).
   - **Prazo da rodada** (⚙ do anfitrião): a rodada fecha sozinha 1 a 10 minutos depois da primeira ação, mesmo que
     alguém não tenha declarado (o personagem dele fica parado). A faixa da rodada mostra a contagem.
   - **Se o Narrador falhar** (internet caiu, Claude sobrecarregado, limite de uso): aparece o motivo em português e
     as ações continuam na rodada. O anfitrião toca em **Fechar rodada** para tentar de novo.
   - **Combate:** uma faixa acima da rodada mostra a ordem pela DES, de quem é a vez e como cada um está.
   - **📜 Resumo até aqui** (aba Dúvidas): o Narrador resume a história só com o que o seu personagem sabe.
7. Voz do Narrador e trilha tocam no PC do anfitrião. Para todos ouvirem, compartilhe o áudio numa chamada (Discord etc.).
8. Para voltar a jogar sozinho: **Convidar → Encerrar o grupo** (o link deixa de funcionar).

A conversa do grupo fica em `campanha/chat-grupo.jsonl`, separada do modo solo. Opções avançadas: `Grupo.bat --rede`
também aceita conexões pela rede local ou Tailscale; `Grupo.bat --sem-tunel` não abre o túnel.

## O que esta mesa tem de D&D 5ª edição

- **Ficha** (`personagens/ficha-modelo.md`): raça, classe, nível, XP, antecedente e tendência; os seis valores com
  modificador e salvaguarda (P = proficiente); PV, PV temporários, Dados de Vida, CA, Iniciativa, Deslocamento,
  proficiência, percepção passiva, Inspiração, condições, exaustão e as salvaguardas contra a morte; as 18 perícias
  (P/E); os ataques com bônus e dano; a magia com CD, ataque, espaços por nível e a lista; características,
  proficiências, equipamento e personalidade (traços, ideais, vínculos, defeitos).
- **Painel:** escudo da CA, barra de PV (com os temporários), as bolinhas contra a morte quando cai a 0, os seis
  modificadores com as salvaguardas, os espaços de magia como losangos que se apagam, perícias (o botão esconde as
  não proficientes) e os ataques.
- **Dados:** `rolar.py` rola o d20 de verdade: teste e salvaguarda contra a CD (com vantagem e desvantagem, mostrando o
  dado descartado), ataque contra a CA que já rola o dano (20 natural = crítico com dados em dobro; 1 natural erra),
  dano, salvaguarda contra a morte, iniciativa, os atributos 4d6 e rolagens livres (2d6+1d4+3).
- **Caixinhas:** ⭐ Uso Inspiração (vantagem num teste importante) e 🔥 Uso recurso (espaço de magia, Fúria, Surto de Ação...).
- **Cena:** `campanha/estado-atual.md` tem "Dia e hora no jogo", "Local" e "Clima e luz".
- **Trilha sonora:** climas `cidade` (tavernas), `natureza` (estrada), `sagrado` (templos), `ritual` (magia arcana),
  `horror` (mortos-vivos e aberrações), além dos de sempre.
- **Criação de personagem** (`ferramentas/criar-ficha.html`): as 9 raças com sub-raças, as 12 classes, os três métodos de
  valores (conjunto padrão, 4d6, 27 pontos), os 13 antecedentes, as perícias da classe (e a especialização do ladino),
  truques e magias de 1º nível dos conjuradores, o equipamento inicial com CA e ataques calculados.
- **Livros:** o Livro do Jogador (`regras/livro.pdf`), o Guia do Mestre (`regras/livro-mestre.pdf`) e o Manual dos
  Monstros (`regras/livro-monstros.pdf`); `py -3.12 ferramentas/preparar_suplementos.py` gera o texto dos dois últimos.
- **Regras:** `regras/resumo.md` resume as regras com páginas e as tabelas (raças, classes, XP, armaduras, armas,
  condições, encontros); `regras/regras-da-casa.md` guarda as decisões da mesa.

## Jogar várias mesas no mesmo PC

Cada mesa usa as suas portas (Vampiro 8765, Lobisomem 8766, Cthulhu 8767, Mighty Blade 8768, D&D 8769), então dá para deixar mais de uma aberta.
A voz natural (Chatterbox, ~5 GB) é instalada uma vez só: se esta mesa não tiver a sua, ela usa a de uma mesa
vizinha na mesma pasta (`RPG/Vampiro`, por exemplo). Kokoro, Whisper, Python e Claude Code servem para todas.

## Como jogar

1. Abra o terminal nesta pasta e rode `claude`.
2. (Opcional) Monte seu personagem antes: abra `ferramentas/criar-ficha.html` no navegador,
   siga as 7 etapas e no fim clique em **Baixar .md** (ou **Copiar ficha**). Salve o arquivo em `personagens/`.
3. Diga: **"Vamos começar a Sessão Zero."** O Mestre monta a campanha e o personagem com você
   (se a ficha já estiver em `personagens/`, ele só confere e segue para a primeira cena).
4. Nas próximas vezes: **"Vamos continuar a campanha."**
5. Comandos úteis durante o jogo:
   - `com voz` / `sem voz` (a voz começa desligada; também liga na engrenagem ⚙ da interface)
   - `(pergunta fora do jogo)` — entre parênteses, ex.: `(quantos espaços de magia eu tenho?)`
   - `fim da sessão` — ele resume, dá a experiência de cada um e deixa o gancho anotado
6. Dica: aperte **Shift+Tab** pra deixar o Claude Code aceitar edições automaticamente; assim ele não
   pede confirmação toda vez que atualizar a ficha. Os comandos de dados e voz já estão liberados em `.claude/settings.json`.

## Jogar falando (microfone + Whisper)

Instalação (uma vez): `py -3.12 -m pip install faster-whisper sounddevice keyboard`
(o modelo do Whisper, ~1,6 GB, baixa sozinho na primeira vez; roda na placa de vídeo se o PyTorch CUDA estiver instalado).

1. Ligue o microfone na engrenagem ⚙ da mesa (ou dê dois cliques em **`Microfone.bat`**). Uma janelinha fica por cima,
   no canto da tela, e passa a abrir sozinha junto com a mesa. Para desligar, use a engrenagem.
2. Com a janela do jogo em foco, aperte **F9** e fale: a transcrição aparece na janelinha.
3. Aperte **F9** de novo: o texto é colado e enviado. **F10** cancela.
   Desmarque "Enviar sozinho" se quiser revisar antes de apertar Enter.
- Se o Ctrl+V não colar no seu terminal: `pyw -3.12 ferramentas/microfone.py --digitar`.
- Outra tecla: `pyw -3.12 ferramentas/microfone.py --tecla f8`. Erros ficam em `ferramentas/microfone.log`.

## O que tem aqui

| Pasta/arquivo | O quê |
|---|---|
| `CLAUDE.md` | Instruções do Mestre (o Claude Code lê sozinho) |
| `campanha/` | Memória da campanha: estado atual, PNJs, locais, pontas soltas, resumos de sessão |
| `personagens/` | Fichas |
| `regras/livro.pdf` e `livro.txt` | O livro e o texto dele para busca (as tabelas em imagem só no PDF) |
| `regras/resumo.md`, `indice-livro.md` | Resumo das regras e mapa de páginas |
| `ferramentas/rolar.py` | Dados de verdade: d20 com vantagem, ataques, dano, contra a morte (log em `campanha/rolagens.log`) |
| `ferramentas/falar.py`, `voz_servidor.py`, `vozes.json` | Voz local com Chatterbox ou Kokoro (o servidor fica aberto com o modelo carregado; abre sozinho na primeira fala; `falar.py --desligar` fecha) |
| `ferramentas/microfone.py`, `Microfone.bat` | Aperte para falar (Whisper offline) |
| `Iniciar.bat` | Atalho principal: procura atualização e abre a mesa |
| `Testar.bat`, `testes/` | Testa a mesa inteira em ~30 s numa cópia descartável (Narrador falso: não gasta o plano nem mexe na campanha) |
| `ferramentas/combate.py` | Painel de combate da interface (o Mestre usa) |
| `ferramentas/mesa.py` | Guardar / carregar / zerar campanha |
| `campanhas-salvas/`, `modelos/` | Campanhas guardadas e os arquivos em branco de uma campanha nova |
| `ferramentas/criar-ficha.html` | Assistente de criação de personagem (abre no navegador; gera também o PDF da ficha) |

## A voz do Narrador

**Pela internet (recomendado):** em ⚙ → Voz do Narrador, escolha **OpenAI** (ótima e barata) ou **ElevenLabs**
(a mais natural) e cole a chave da sua conta. A voz toca no navegador de cada jogador, no celular também, sem
chamada no Discord; cada um liga ou desliga em "Ouvir a voz do Narrador". O Narrador usa a voz escolhida ali, e cada
personagem ganha uma voz própria sozinho (feminina ou masculina). Para fixar a voz de um personagem, ponha no
`ferramentas/vozes.json` o campo `"openai": "nome-da-voz"` ou `"elevenlabs": "id-da-voz"`. O serviço cobra pelo texto
falado; erros aparecem na tela e em `campanha/fala.log`.

**Falar em vez de digitar:** o botão 🎤 ao lado da caixa de texto usa o reconhecimento de voz do navegador
(Chrome, Edge e Safari; no Firefox o botão não aparece). Toque, fale e toque de novo; revise e envie.

**No PC, sem internet (IA local, mais robótica):**
- Motor principal: **Chatterbox** (mais natural, com emoção), instalado à parte em `ferramentas/.venv-chatterbox`
  (PyTorch com CUDA 12.8 + `chatterbox-tts`). Reserva automática: **Kokoro** (mais rápido e robótico).
  Para trocar, mude `"_motor"` em `ferramentas/vozes.json` para `"kokoro"` ou `"chatterbox"` e rode
  `py -3.12 ferramentas/falar.py --desligar` (a próxima fala abre o motor novo).
- A voz de cada personagem vem de uma gravação de referência de ~10 s em `ferramentas/vozes-ref/`
  (campo `ref` no `vozes.json`). As atuais foram geradas pelo Kokoro; uma gravação humana limpa
  (sem música, sem eco) deixa a voz bem mais natural.
- O Mestre marca a interpretação no texto falado: emoção por trecho e `(pausa)`, `(suspiro)`, `(risada)`…
  (lista em `ferramentas/voz_marcas.py`). Esses marcadores não são lidos.
- O Chatterbox usa ~3,5 GB da placa de vídeo; com o Whisper do microfone, uns 6 GB. Feche jogos pesados ao jogar.
  Com mais de uma mesa aberta, o servidor de voz é um só (o da primeira que falar).
- A primeira palavra leva ~3 s; erros ficam em `campanha/fala.log`.

## Uso
Uma sessão longa e falada gasta bastante do limite do plano. Se bater no limite, é só esperar renovar:
o estado fica salvo.
