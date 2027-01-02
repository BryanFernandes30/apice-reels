# Rotina diária de vídeos da Ápice (@apice.studioweb)
Conta Instagram (Windsor, connector `instagram`): account id 17841475152804359.
1. Calendário: 2026-12-09 → v02 … 2026-12-14 → v07 (specs em tools/specs, legendas em tools/captions.md). Depois, novos vídeos criados a partir dos números (ver abaixo).
2. Render: `tools/mk.sh N nome beat shift cuts dur` (ver gen.py: imprime os parâmetros de cada vídeo). Saída em tools/out/. Copiar para reels/AAAA-MM-DD-videoNN.mp4.
3. Publicar — FEED ALTERNADO entre Reel e carrossel (pedido do Bryan em 23/12, substitui o "sem Reel"): veja na Windsor (get_data, media_type) o formato do ÚLTIMO post de feed do perfil, de qualquer origem — o Bryan também posta por conta própria (Reels e carrosséis) — e use o OUTRO: se o último foi Reel (REELS), hoje é carrossel; se foi carrossel ou imagem (CAROUSEL_ALBUM/IMAGE), hoje é Reel. Nunca dois Reels nem dois carrosséis seguidos no feed. Escolha também cores diferentes das dos posts do Bryan daquele dia, quando der para ver pela miniatura (media_thumbnail_url/media_url).
   - Dia de REEL: o vídeo do dia com Windsor create_video_post (video_url, legenda do dia, share_to_feed=true). Não há carrossel nesse dia.
   - Dia de CARROSSEL: imagens 4:5 geradas do mesmo spec (`node tools/render-static.mjs tools/specs/vNN.json tools/out/carrossel AAAA-MM-DD-carrossel`, uma imagem por cena; na capa acrescentar 'Deslize →') com create_carousel_post e a legenda do dia.
   - STORIES: todo dia, o vídeo do dia com create_story (video_url).
   - Facebook (se houver Página conectada em facebook_organic na Windsor): o vídeo do dia com create_reel (mesma legenda) e create_video_story. Sem Página conectada, pular e avisar no resumo.
   Arquivos vão para reels/ com a data no nome; URL pública https://raw.githubusercontent.com/BryanFernandes30/apice-reels/main/reels/<arquivo>.
   Em tools/publicados.md, registrar sempre o formato do feed ("Reel" ou "carrossel") e as 4 chaves de visual.
4. Limpeza: remover de reels/ arquivos com data de 2 dias atrás ou mais e reescrever o histórico (branch órfão + force-push) para não restar o vídeo.
5. Análise: Windsor get_data (connector instagram) → visualizações/alcance/curtidas por mídia → refazer o formato dos mais vistos com tema novo.
Regras: sem números, depoimentos ou promessas inventadas; texto em português; sem áudio de terceiros.

## Visual (variar sempre) — pedido do Bryan em 09/12
O Instagram NÃO pode ficar só com fundo escuro nem só com as cores do logo. Cada spec tem 4 chaves de visual (ampliadas em 23/12 a pedido do Bryan: mudar cores e formatos dos vídeos):
- theme: claro, azul, verde, amarelo, coral, lilas, rosa, menta, ceu, limao, tangerina e as NOVAS vinho, oceano, areia, cereja, lavanda, pessego, turquesa; escuro e grafite só de vez em quando (paletas em tools/template.html, objeto THEMES; pode criar paletas novas, com bom contraste).
- bg: contours, rings, grid, stripes, blobs, waves e os NOVOS squares (quadrados girando), bars (barras de equalizador), orbit (órbitas com pontos), split (painel diagonal).
- layout: left, center, card e os NOVOS bottom (texto embaixo) e band (faixa de cor atrás do texto). card e band só com paletas que têm a chave card no THEMES.
- anim (entrada do texto): rise (sobe, o padrão antigo), pop (cresce), slide (vem da esquerda), blur (desfoca e entra).
Regra: o novo post nunca repete theme, bg, layout nem anim dos 2 posts anteriores (ver tools/publicados.md). Até cada opção nova ter sido usada uma vez, prefira as NOVAS. Varie também o formato do conteúdo (lista numerada, mito x verdade, checklist, erros, processo, pergunta+relatório, dica rápida, comparação antes x depois, pergunta e resposta) e a duração (entre 12 e 25 s). Atribuição atual em tools/gen.py (dict VIS): v03 claro/grid/left, v04 coral/stripes/center, v05 azul/rings/card, v06 verde/waves/left, v07 amarelo/blobs/center. Temas novos (a partir de v08): combinar paletas ainda pouco usadas (lilas, rosa, menta, claro...) com bg/layout diferentes.
Regra do Bryan (18/12): NENHUM vídeo, carrossel, legenda ou visual pode ter qualquer referência a Natal, Ano Novo ou festas de fim de ano (nem texto, nem tema, nem cores/enfeites natalinos, nem frases como "fim de ano", "2027" ou "virada"). Manter sempre o tema atemporal, sobre os serviços da Ápice.


## Estilo "trilha até o topo" nos dias de Reel (pedido do Bryan em 29/12)
Nos dias de REEL, alternar o estilo do vídeo: um Reel no estilo TRILHA, o próximo no estilo PADRÃO (template.html), e assim por diante. Veja em tools/publicados.md o estilo do último Reel e use o outro. Em dia de carrossel, o vídeo do story segue o estilo padrão.
- Referência: vídeo "Do zero ao topo" do Bryan — uma trilha sobe a montanha com contador de altitude; em cada parada aparece um serviço com uma tela animada; no topo, bandeira, frase final, botão "Chamar no WhatsApp", (11) 91094-6968 e @apice.studioweb.
- SEMPRE versão clara: fundo claro e o 1º quadro já mostrando a capa completa (título visível no tempo 0), porque o Instagram usa esse quadro como capa do Reel.
- Modelo: tools/template-trilha.html. Exemplo de spec: tools/specs/t01.json. Specs novos: tools/specs/tNN.json com "template":"template-trilha.html", "palette" (areia, ceu, menta, lavanda, pessego, limao — nunca repetir a do Reel trilha anterior) e "stops": [capa, 3 a 5 paradas, topo].
  - capa: {alt:0, hold:~2.4, title (pode ter <span class='acc'>…</span> e <br>), sub}
  - parada: {alt, hold:~3.0, title curto (até ~22 letras), sub (até ~55 letras), mock}
  - topo: {alt, hold:~4.5, title, sub, cta, phone:"(11) 91094-6968", handle:"@apice.studioweb"}
  - mock.type: search {query, result} · site {headline, button} · chat {ask, reply} · report {title, rows:[[rótulo, % da barra]] — só barras, nunca números} · checklist {title, items:[…]}
  - Cada vídeo trilha tem um TEMA NOVO (ex.: caminho do cliente, o que vem incluso, do zero ao site no ar, como aparecer no Google), sem repetir o anterior. Altitudes crescentes, no fim entre 2.000 e 3.000 m.
- Render: `tools/mk-trilha.sh specs/tNN.json out/AAAA-MM-DD-trilhaNN.mp4` (vídeo + trilha sonora). Conferir quadros no tempo 0 (capa clara e legível), no meio de uma parada e no topo.
- Em tools/publicados.md, registrar o estilo do Reel: "Reel trilha [palette]" ou "Reel padrão [theme/bg/layout/anim]".
