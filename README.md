# Mesa de D&D

Uma mesa de RPG completa de *Dungeons & Dragons* (5ª edição, em português) em que o **Claude é o Mestre**. Você joga sozinho ou com amigos pela internet; o Claude descreve masmorras, cidades e ermos, interpreta PdMs e monstros, rola os d20 de verdade, cuida da sua ficha e lembra de cada missão.

## O que a mesa faz

- **Solo ou em grupo:** jogue sozinho ou abra a mesa para os amigos com um link. Eles entram pelo navegador (no celular também), sem instalar nada. Cada um declara a ação do seu personagem, a rodada fecha e o Mestre responde a todos de uma vez. Há ações privadas, que só o Mestre vê.
- **Regras do livro de verdade:** testes e salvaguardas contra a CD com vantagem e desvantagem, ataque contra a CA com crítico, salvaguardas contra a morte, magia com espaços e concentração, descansos, experiência e níveis. O Mestre consulta o Livro do Jogador, o Guia do Mestre e o Manual dos Monstros e cita a página.
- **Ficha viva:** PV, CA, espaços de magia, condições e Inspiração sempre à vista e atualizados pelo Mestre.
- **Dados de verdade:** toda rolagem sai de um rolador de verdade e fica registrada. O Mestre não inventa resultado.
- **Criação de personagem:** assistente passo a passo (raça, classe, valores, antecedente, perícias, magias, equipamento) ou crie conversando com o Mestre.
- **Memória da campanha, trilha sonora, notas, itens e painel de combate.**
- **Testada:** `Testar.bat` testa a mesa inteira numa cópia descartável, com um Mestre falso, sem gastar o seu plano.

Funciona com a assinatura do Claude (pelo Claude Code) ou com uma chave da DeepSeek.

## Instalar (Windows)

1. Baixe o **[DnDMesa-Instalador.exe](https://github.com/GuilhermeRochaR/dnd-mesa/releases/download/instalador/DnDMesa-Instalador.exe)**.
2. Rode. Se aparecer *"O Windows protegeu o computador"*, clique em **Mais informações → Executar assim mesmo**.
3. Os modelos de IA local já vêm marcados: o microfone (Whisper) e, se o PC tiver placa NVIDIA de 8 GB, as imagens offline (FLUX.2 klein, ~16 GB de download). O instalador confere a placa, o driver e o espaço em disco, baixa, configura e testa cada um. Se preferir, desmarque e baixe depois pela engrenagem ⚙ da mesa.
4. No fim, entre na sua conta do Claude (ou use uma chave da DeepSeek nas configurações).
5. Abra pelo atalho **Dungeons & Dragons**. A mesa se atualiza sozinha toda vez que é aberta.

Os livros não vêm junto: indique o seu `livro.pdf` (o Livro do Jogador) na instalação e copie o Guia do Mestre e o Manual dos Monstros para `regras/` como `livro-mestre.pdf` e `livro-monstros.pdf`.

Detalhes, instalação manual, jogo em grupo e comandos: [LEIA-ME.md](LEIA-ME.md).

## Projetos irmãos

Mesas que compartilham o mesmo motor (interface, jogo em grupo, trilha, testes), cada uma com as regras do seu jogo:
[Vampiro: A Máscara](https://github.com/GuilhermeRochaR/vampiro-mesa) ·
[Lobisomem: O Apocalipse](https://github.com/GuilhermeRochaR/lobisomem-mesa) ·
[Chamado de Cthulhu](https://github.com/GuilhermeRochaR/cthulhu-mesa) · Mighty Blade · D&D 5ª edição

*Projeto de fã, sem ligação com os donos dos jogos. Nenhum texto dos livros é distribuído aqui.*
