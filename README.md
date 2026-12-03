# sana-site

Site do app **Sana** – https://sana.werker.com.br. HTML/CSS estático publicado com GitHub Pages
(domínio em `CNAME`). Inglês na raiz, português em `/pt/`.

## Estrutura

| Caminho | O que é |
|---|---|
| `index.html`, `pt/index.html` | Páginas iniciais (EN/PT) com seção "Guias" |
| `about.html`, `pt/about.html`, `privacy.html` | Sobre e política de privacidade |
| `<8 guias>.html`, `pt/<8 guias>.html` | Guias de busca (gerados por `tools/make_guides.py`) |
| `assets/style.css`, `assets/scene.js`, `assets/share.png` | Estilo, animação da home e imagem de compartilhamento |
| `sitemap.xml`, `robots.txt`, `llms.txt` | Busca e IA |
| `app-ads.txt` | Declaração de anúncios (AdMob, `pub-9324559751337302`) |
| `google8c55cfb1e8303fe3.html` | **Verificação do Google Search Console. Não apagar.** |

## Guias (SEO)

Os 16 arquivos de guia são **gerados**: edite `tools/make_guides.py` (textos em `PAGES`, endereços em `SLUGS`)
e rode `python3 tools/make_guides.py` na raiz do repositório. O script reescreve os arquivos; confira o
`git diff` antes de publicar. A seção "Guias" das páginas iniciais e o `sitemap.xml` ainda são editados à mão
quando entra um guia novo (inclua o par EN/PT com `hreflang`).

## Publicar

`git push` na branch `main`; o GitHub Pages publica em 1 a 5 minutos.

## Regras de conteúdo

- O Sana é **só para iPad**. Não prometa outros tablets (o guia "tablet" explica isso).
- Hoje o app é "grátis, com anúncios discretos". A compra "Remover anúncios" está desligada no app; se for
  reativada, atualize `index.html`, `pt/index.html` e `llms.txt`.
- Não use dados pessoais nas páginas além do contato público `contato@amaral.pro`.

## Google Search Console

Propriedade `https://sana.werker.com.br/` (prefixo de URL), verificada pelo arquivo HTML acima. Sitemap enviado.
Pedidos de indexação têm cota diária (cerca de 10).
