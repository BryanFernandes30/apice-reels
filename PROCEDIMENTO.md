# Rotina diária de vídeos da Ápice (@apice.studioweb)
Conta Instagram (Windsor, connector `instagram`): account id 17841475152804359.
1. Calendário: 2026-12-09 → v02 … 2026-12-14 → v07 (specs em tools/specs, legendas em tools/captions.md). Depois, novos vídeos criados a partir dos números (ver abaixo).
2. Render: `tools/mk.sh N nome beat shift cuts dur` (ver gen.py: imprime os parâmetros de cada vídeo). Saída em tools/out/. Copiar para reels/AAAA-MM-DD-videoNN.mp4.
3. Publicar (feed e stories SEPARADOS, sempre no mesmo dia): FEED = carrossel de imagens 4:5 geradas do mesmo spec (`node tools/render-static.mjs tools/specs/vNN.json tools/out/carrossel AAAA-MM-DD-carrossel`, uma imagem por cena; na capa acrescentar 'Deslize →') publicado com Windsor create_carousel_post e a legenda do dia. STORIES = o vídeo do dia, com create_story (video_url). Sem Reel. Arquivos vão para reels/ com a data no nome; URL pública https://raw.githubusercontent.com/BryanFernandes30/apice-reels/main/reels/<arquivo>.
4. Limpeza: remover de reels/ arquivos com data de 2 dias atrás ou mais e reescrever o histórico (branch órfão + force-push) para não restar o vídeo.
5. Análise: Windsor get_data (connector instagram) → visualizações/alcance/curtidas por mídia → refazer o formato dos mais vistos com tema novo.
Regras: sem números, depoimentos ou promessas inventadas; texto em português; sem áudio de terceiros.

## Visual (variar sempre) — pedido do Bryan em 09/12
O Instagram NÃO pode ficar só com fundo escuro nem só com as cores do logo. Cada spec tem 3 chaves de visual:
- theme: escuro (só de vez em quando), claro, azul, verde, amarelo, coral, lilas, rosa, menta (paletas em tools/template.html, objeto THEMES; pode criar paletas novas, com bom contraste).
- bg: contours, rings, grid, stripes, blobs, waves.
- layout: left, center, card.
Regra: o novo post nunca repete o theme nem o bg dos 2 posts anteriores (ver tools/publicados.md). Prefira temas claros/vivos. Atribuição atual em tools/gen.py (dict VIS): v03 claro/grid/left, v04 coral/stripes/center, v05 azul/rings/card, v06 verde/waves/left, v07 amarelo/blobs/center. Temas novos (a partir de v08): combinar paletas ainda pouco usadas (lilas, rosa, menta, claro...) com bg/layout diferentes.
Regra do Bryan (18/12): NENHUM vídeo, carrossel, legenda ou visual pode ter qualquer referência a Natal, Ano Novo ou festas de fim de ano (nem texto, nem tema, nem cores/enfeites natalinos, nem frases como "fim de ano", "2027" ou "virada"). Manter sempre o tema atemporal, sobre os serviços da Ápice.
