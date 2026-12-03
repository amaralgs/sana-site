# -*- coding: utf-8 -*-
import os, html

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..") + os.sep
BASE = "https://sana.werker.com.br/"
APPSTORE = "https://apps.apple.com/app/id6817953132"
DATE = "2026-11-30"

# (key, en_slug, pt_slug)
SLUGS = {
    "how": ("how-to-turn-old-ipad-into-digital-picture-frame.html",
            "como-transformar-ipad-antigo-em-porta-retrato-digital.html"),
    "vs": ("old-ipad-or-buy-digital-picture-frame.html",
           "ipad-antigo-ou-comprar-porta-retrato-digital.html"),
    "on": ("keep-ipad-on-all-day-as-picture-frame.html",
           "deixar-ipad-ligado-o-dia-todo-como-porta-retrato.html"),
    "tab": ("use-tablet-as-digital-picture-frame-ipad.html",
            "tablet-como-porta-retrato-digital-ipad.html"),
    "frame": ("ipad-picture-frame-how-to-choose.html",
              "moldura-para-ipad-porta-retrato.html"),
    "uses": ("what-to-do-with-an-old-ipad.html",
             "o-que-fazer-com-ipad-antigo.html"),
}

PAGES = {}

PAGES[("frame", "pt")] = dict(
    title="Moldura para iPad: como colocar o iPad em um porta-retrato",
    desc="Como escolher e montar uma moldura para iPad e usar o iPad em porta-retrato: medidas, passe-partout, cabo de energia, ventilação e alternativas sem moldura.",
    h1="Moldura para iPad: como colocar o iPad em um porta-retrato",
    body="""
<p>Colocar o iPad em uma moldura é o que o faz parecer um porta-retrato de verdade, em vez de um tablet encostado na estante. Existem dois caminhos: uma moldura com passe-partout, que dá o melhor visual, e um suporte simples, que é mais rápido. Veja o que observar nos dois.</p>

<h2>Opção 1 – Moldura com passe-partout</h2>
<ul>
<li><strong>Meça o seu iPad.</strong> Anote largura, altura e espessura do seu modelo (as medidas oficiais estão nas especificações técnicas do aparelho, no site da Apple). Cada geração de iPad tem um tamanho diferente.</li>
<li><strong>A abertura do passe-partout deve mostrar só a tela.</strong> O iPad fica atrás do passe-partout, que esconde as bordas pretas e deixa visível apenas a imagem.</li>
<li><strong>Profundidade.</strong> A moldura precisa ter fundo para o iPad e o conector do cabo. Molduras do tipo caixa (quadro com fundo fundo) costumam resolver; molduras rasas, de foto comum, em geral não servem.</li>
<li><strong>Sem vidro na frente da tela.</strong> No Sana, você toca duas vezes na tela para abrir as Configurações. Com vidro ou acrílico na frente, o toque pode falhar. Use só o passe-partout.</li>
<li><strong>Passagem para o cabo.</strong> Abra uma pequena saída no fundo ou na lateral. Um cabo fino ou com conector em ângulo ajuda a manter tudo rente.</li>
<li><strong>Ventilação.</strong> Não vede completamente o iPad e deixe uma folga atrás. Evite sol direto: calor é o que mais desgasta a bateria.</li>
</ul>

<h2>Opção 2 – Suporte ou capa com apoio</h2>
<p>É a forma mais rápida: o iPad apoiado em uma estante, em um suporte de mesa ou em uma capa com apoio. Não tem o visual de moldura, mas tem a vantagem de ser fácil de tirar e de usar o iPad para outras coisas quando quiser.</p>

<h2>Onde achar uma moldura</h2>
<p>Lojas de molduras e de decoração vendem quadros do tipo caixa em vários tamanhos; também dá para encomendar uma moldura sob medida. Na <a href="./#frame">página inicial</a> há um exemplo de moldura de madeira. O Sana não tem qualquer vínculo com vendedores nem recebe comissão por indicações.</p>

<h2>Depois da moldura: o app</h2>
<p>Com o iPad na moldura e na tomada, abra o <a href="__APPSTORE__">Sana</a>, escolha os álbuns e defina o modo noturno. O passo a passo está em <a href="__LINK_how__">como transformar um iPad antigo em porta-retrato digital</a>, e as dicas para deixá-lo ligado o dia todo estão em <a href="__LINK_on__">como deixar o iPad ligado o dia todo</a>.</p>
""",
    cta_h="Coloque o seu iPad em um porta-retrato",
    cta_p="O Sana é grátis, não pede conta e mantém suas fotos no seu aparelho.",
    cta_btn="Baixar na App Store",
)

PAGES[("frame", "en")] = dict(
    title="iPad picture frame: how to choose a frame for your iPad",
    desc="How to choose and build a frame for an iPad and use it as a digital picture frame: measurements, mat, power cable, ventilation and options without a frame.",
    h1="iPad picture frame: how to put an iPad in a frame",
    body="""
<p>Putting an iPad in a frame is what makes it look like a real picture frame instead of a tablet leaning on a shelf. There are two routes: a frame with a mat, which looks best, and a simple stand, which is faster. Here is what to look for in each.</p>

<h2>Option 1 – A frame with a mat</h2>
<ul>
<li><strong>Measure your iPad.</strong> Note the width, height and thickness of your model (the official dimensions are in the technical specifications on Apple’s website). Every generation is a different size.</li>
<li><strong>The mat opening should show only the screen.</strong> The iPad sits behind the mat, which hides the black bezel and shows only the picture.</li>
<li><strong>Depth.</strong> The frame needs room for the iPad and the cable connector. Shadow-box frames (deep frames) usually work; shallow photo frames usually do not.</li>
<li><strong>No glass in front of the screen.</strong> In Sana you double-tap the screen to open Settings. With glass or acrylic in front, touch may not work. Use the mat only.</li>
<li><strong>A path for the cable.</strong> Cut a small exit at the back or the side. A thin cable or a right-angle connector helps keep everything flush.</li>
<li><strong>Ventilation.</strong> Do not seal the iPad in completely and leave some space behind it. Avoid direct sun: heat is what wears a battery out.</li>
</ul>

<h2>Option 2 – A stand or a kickstand case</h2>
<p>This is the quickest way: the iPad on a shelf, a desk stand or a case with a kickstand. It does not have the frame look, but it is easy to take down and to use the iPad for something else whenever you like.</p>

<h2>Where to find a frame</h2>
<p>Frame shops and home-decor stores sell shadow-box frames in many sizes, and a custom frame can be made to measure. The <a href="./#frame">home page</a> shows an example of a wooden frame. Sana has no connection with any seller and receives no commission for referrals.</p>

<h2>After the frame: the app</h2>
<p>With the iPad in the frame and plugged in, open <a href="__APPSTORE__">Sana</a>, choose your albums and set night mode. The step-by-step is in <a href="__LINK_how__">how to turn an old iPad into a digital picture frame</a>, and tips for running it all day are in <a href="__LINK_on__">keeping an iPad on all day as a picture frame</a>.</p>
""",
    cta_h="Put your iPad in a picture frame",
    cta_p="Sana is free, has no account and keeps your photos on your device.",
    cta_btn="Download on the App Store",
)

PAGES[("uses", "pt")] = dict(
    title="O que fazer com um iPad antigo: 8 usos (o melhor é um porta-retrato)",
    desc="Tem um iPad antigo parado? Veja 8 usos para ele: porta-retrato digital, leitor, painel da cozinha, controle da casa, segunda tela, videochamada e mais.",
    h1="O que fazer com um iPad antigo: 8 ideias de uso",
    body="""
<p>A maioria dos iPads antigos ainda funciona bem; o que acontece é que eles ficam para trás nos apps mais pesados e no desempenho do dia a dia. Em vez de deixá-lo na gaveta, aqui estão ideias de uso que não exigem um aparelho potente.</p>

<h2>1. Porta-retrato digital</h2>
<p>É o uso que mais combina com um iPad antigo: tela grande e nítida, sempre na tomada, mostrando as fotos da família. Com um app como o <a href="__APPSTORE__">Sana</a> (grátis) leva uns dez minutos. Veja o <a href="__LINK_how__">passo a passo</a> e as dicas de <a href="__LINK_frame__">moldura para iPad</a>.</p>

<h2>2. Leitor de livros e revistas</h2>
<p>Livros, PDFs e revistas funcionam bem mesmo em modelos antigos, e a tela grande ajuda em quadrinhos e partituras.</p>

<h2>3. Painel da cozinha</h2>
<p>Receitas, cronômetros, lista de compras e vídeos de culinária ficam à vista, apoiados em um suporte longe da pia.</p>

<h2>4. Painel de controle da casa</h2>
<p>Com o app Casa, o iPad pode ficar em uma parede ou mesa para ver e acionar luzes, tomadas e outros acessórios compatíveis.</p>

<h2>5. Segunda tela</h2>
<p>Recursos como o Sidecar permitem usar o iPad como segunda tela de um Mac compatível. Confira na Apple os modelos suportados.</p>

<h2>6. iPad das crianças</h2>
<p>Com o Tempo de Uso e o Acesso Guiado, dá para limitar o iPad a poucos apps e a horários definidos, sem gastar com um aparelho novo.</p>

<h2>7. Videochamada fixa para a família</h2>
<p>Um iPad apoiado em um lugar fixo, na tomada, facilita ligar para os avós ou para quem mora longe, sem precisar segurar o celular.</p>

<h2>8. Vender, doar ou reciclar</h2>
<p>Se não for usar, vale vender, doar ou entregar para reciclagem. Veja se a Apple tem programa de troca no seu país. Antes, apague o conteúdo e saia do iCloud.</p>

<h2>Qual escolher?</h2>
<p>Se o iPad vai ficar parado, na tomada, em um lugar visível, o porta-retrato é o uso mais simples e o que mais traz alegria. Se o seu iPad não roda o iPadOS 15 ou mais recente, os apps atuais podem não instalar; nesse caso, uma das opções 2, 3 ou 8 é mais realista.</p>
""",
    cta_h="Comece pelo porta-retrato",
    cta_p="O Sana é grátis, não pede conta e mantém suas fotos no seu aparelho.",
    cta_btn="Baixar na App Store",
)

PAGES[("uses", "en")] = dict(
    title="What to do with an old iPad: 8 uses (the best one is a picture frame)",
    desc="Got an old iPad sitting around? Here are 8 uses for it: digital picture frame, e-reader, kitchen display, home control panel, second screen, video calls and more.",
    h1="What to do with an old iPad: 8 ideas",
    body="""
<p>Most old iPads still work well; they simply fall behind on heavy apps and everyday speed. Instead of leaving it in a drawer, here are ideas that do not need a powerful device.</p>

<h2>1. A digital picture frame</h2>
<p>This is the use that suits an old iPad best: a big, sharp screen, always plugged in, showing your family photos. With an app like <a href="__APPSTORE__">Sana</a> (free) it takes about ten minutes. See the <a href="__LINK_how__">step-by-step guide</a> and the tips on an <a href="__LINK_frame__">iPad picture frame</a>.</p>

<h2>2. An e-reader</h2>
<p>Books, PDFs and magazines work well even on older models, and the large screen helps with comics and sheet music.</p>

<h2>3. A kitchen display</h2>
<p>Recipes, timers, shopping lists and cooking videos stay in view on a stand away from the sink.</p>

<h2>4. A home control panel</h2>
<p>With the Home app, the iPad can sit on a wall or table to see and control lights, plugs and other compatible accessories.</p>

<h2>5. A second screen</h2>
<p>Features such as Sidecar let you use the iPad as a second display for a compatible Mac. Check Apple’s list of supported models.</p>

<h2>6. A kids’ iPad</h2>
<p>With Screen Time and Guided Access you can limit the iPad to a few apps and set hours, without buying a new device.</p>

<h2>7. A fixed video-call screen for the family</h2>
<p>An iPad on a stand, plugged in, makes it easy to call grandparents or relatives far away without holding a phone.</p>

<h2>8. Sell, donate or recycle</h2>
<p>If you will not use it, sell it, donate it or take it to recycling. Check whether Apple has a trade-in programme in your country. Before that, erase it and sign out of iCloud.</p>

<h2>Which one to choose?</h2>
<p>If the iPad will sit plugged in somewhere visible, a picture frame is the simplest use and the one that brings the most joy. If your iPad cannot run iPadOS 15 or later, current apps may not install; then options 2, 3 or 8 are more realistic.</p>
""",
    cta_h="Start with the picture frame",
    cta_p="Sana is free, has no account and keeps your photos on your device.",
    cta_btn="Download on the App Store",
)

PAGES[("tab", "en")] = dict(
    title="Use a tablet as a digital picture frame: an old iPad works great",
    desc="Turn a spare tablet into a digital picture frame. Which tablets work, why an old iPad is a great choice, and how to set it up for free with the Sana app.",
    h1="Use a tablet as a digital picture frame",
    body="""
<p>A tablet that sits unused in a drawer makes a very good digital picture frame: big, sharp screen, built-in Wi-Fi and storage, and it can show the photos you already have. This page explains which tablets work and how to set one up.</p>

<h2>Which tablets work with Sana</h2>
<p><a href="__APPSTORE__">Sana</a> is made for the <strong>iPad</strong>. It works on any iPad that runs iPadOS 15 or later, which includes, for example, the iPad Air 2, the iPad mini 4, the iPad (5th generation) and every newer model. It does <strong>not</strong> run on Android tablets, Fire tablets or iPhones. If your spare tablet is not an iPad, you will need a photo-frame app made for that system.</p>

<h2>Why an old iPad is a great picture frame</h2>
<ul>
<li><strong>Screen quality.</strong> iPad displays are sharp and bright, and their 4:3 shape suits photos well.</li>
<li><strong>It already works.</strong> No new hardware to buy: you only need a charger and a place to stand it.</li>
<li><strong>Private by design.</strong> Sana reads the albums you choose directly on the device. There is no account and nothing is uploaded.</li>
<li><strong>Free.</strong> Sana is free, with a discreet ad bar from time to time during the day and never in night mode.</li>
</ul>

<h2>How to set it up</h2>
<ol>
<li>Put the photos you want to show in an album in the Photos app (a shared iCloud album also works, and new photos appear on their own).</li>
<li>Install <a href="__APPSTORE__">Sana from the App Store</a> and choose the album, the order (random or sequential) and how long each photo stays on screen.</li>
<li>Set the hours for night mode, when the screen goes black at minimum brightness.</li>
<li>Plug the iPad in and put it on a shelf or in a frame. While Sana is open the screen stays on.</li>
</ol>
<p>The full walk-through is in <a href="__LINK_how__">how to turn an old iPad into a digital picture frame</a>. If you are not sure whether to use a tablet or buy a dedicated frame, read <a href="__LINK_vs__">old iPad or a ready-made digital picture frame</a>.</p>

<h2>Tips for a tablet frame</h2>
<ul>
<li>Use it in landscape for most family photos; portrait photos are shown without cropping.</li>
<li>Keep it away from direct sun and do not cover it with a closed case, so it stays cool. More in <a href="__LINK_on__">keeping an iPad on all day</a>.</li>
<li>A simple wooden frame with a mat makes it look like part of the room.</li>
</ul>
""",
    cta_h="Turn your spare iPad into a picture frame",
    cta_p="Sana is free, has no account and keeps your photos on your device.",
    cta_btn="Download on the App Store",
)

PAGES[("tab", "pt")] = dict(
    title="Tablet como porta-retrato digital: um iPad antigo funciona muito bem",
    desc="Transforme um tablet parado em porta-retrato digital. Quais tablets funcionam, por que um iPad antigo é uma ótima escolha e como configurar de graça com o app Sana.",
    h1="Tablet como porta-retrato digital",
    body="""
<p>Um tablet esquecido na gaveta dá um ótimo porta-retrato digital: tela grande e nítida, Wi-Fi e armazenamento embutidos, e ele mostra as fotos que você já tem. Esta página explica quais tablets funcionam e como configurar um.</p>

<h2>Quais tablets funcionam com o Sana</h2>
<p>O <a href="__APPSTORE__">Sana</a> é feito para o <strong>iPad</strong>. Ele funciona em qualquer iPad com iPadOS 15 ou mais recente, o que inclui, por exemplo, o iPad Air 2, o iPad mini 4, o iPad (5ª geração) e todos os modelos mais novos. Ele <strong>não</strong> funciona em tablets Android, tablets Fire nem no iPhone. Se o seu tablet parado não for um iPad, você vai precisar de um app de porta-retrato feito para o sistema dele.</p>

<h2>Por que um iPad antigo é um ótimo porta-retrato</h2>
<ul>
<li><strong>Qualidade da tela.</strong> As telas de iPad são nítidas e brilhantes, e o formato 4:3 combina bem com fotos.</li>
<li><strong>Já funciona.</strong> Não há aparelho novo para comprar: basta um carregador e um lugar para apoiá-lo.</li>
<li><strong>Privado por natureza.</strong> O Sana lê os álbuns que você escolher direto no aparelho. Não há conta e nada é enviado para a internet.</li>
<li><strong>Grátis.</strong> O Sana é grátis, com uma barra de anúncio discreta de tempos em tempos durante o dia e nunca no modo noturno.</li>
</ul>

<h2>Como configurar</h2>
<ol>
<li>Coloque as fotos que quer exibir em um álbum do app Fotos (um álbum compartilhado do iCloud também serve, e as fotos novas aparecem sozinhas).</li>
<li>Instale o <a href="__APPSTORE__">Sana na App Store</a> e escolha o álbum, a ordem (aleatória ou sequencial) e quanto tempo cada foto fica na tela.</li>
<li>Defina o horário do modo noturno, em que a tela fica preta com brilho mínimo.</li>
<li>Ligue o iPad na tomada e apoie-o em uma estante ou em uma moldura. Enquanto o Sana está aberto, a tela fica acesa.</li>
</ol>
<p>O passo a passo completo está em <a href="__LINK_how__">como transformar um iPad antigo em porta-retrato digital</a>. Se estiver na dúvida entre usar um tablet ou comprar um porta-retrato pronto, leia <a href="__LINK_vs__">iPad antigo ou porta-retrato digital pronto</a>.</p>

<h2>Dicas para um porta-retrato de tablet</h2>
<ul>
<li>Use na horizontal para a maioria das fotos de família; fotos na vertical aparecem sem cortes.</li>
<li>Mantenha longe do sol direto e não cubra com uma capa fechada, para ele não esquentar. Mais em <a href="__LINK_on__">como deixar o iPad ligado o dia todo</a>.</li>
<li>Uma moldura simples de madeira com passe-partout faz o iPad parecer parte da decoração.</li>
</ul>
""",
    cta_h="Transforme seu iPad parado em porta-retrato",
    cta_p="O Sana é grátis, não pede conta e mantém suas fotos no seu aparelho.",
    cta_btn="Baixar na App Store",
)

# ---------------------------------------------------------------- ENGLISH
PAGES[("how", "en")] = dict(
    title="How to turn an old iPad into a digital picture frame (step by step)",
    desc="Use an old iPad as a digital picture frame: pick your albums, plug it in, keep the screen on and put it on a shelf. Free with the Sana app.",
    h1="How to turn an old iPad into a digital picture frame",
    body="""
<p>An iPad you no longer use is a great photo frame: the screen is sharp, it already has Wi-Fi and storage, and it can show the photos you already have. Here is how to set it up in about ten minutes.</p>

<h2>What you need</h2>
<ul>
<li>An iPad running iPadOS 15 or later (any iPad that can still update that far will do).</li>
<li>A charger and a power outlet near where it will stand.</li>
<li>A stand, a case with a kickstand, or a wooden frame (optional but it makes it look like a real picture frame).</li>
<li>A free photo-frame app. We use <a href="__APPSTORE__">Sana</a>, which is free.</li>
</ul>

<h2>Step 1 – Put your photos in an album</h2>
<p>Open the Photos app and create an album with the pictures you want on display. A shared iCloud album works well: when a family member adds a photo to it, the new photo shows up on the frame by itself.</p>

<h2>Step 2 – Install the app</h2>
<p>Download <a href="__APPSTORE__">Sana from the App Store</a>. There is no account to create and nothing is uploaded: the app reads the albums you choose straight from the Photos app, on the device.</p>

<h2>Step 3 – Choose albums, order and timing</h2>
<p>In Sana, double-tap the screen to open Settings. Pick one or more albums, choose random or sequential order, and set how long each photo stays on screen (10 seconds by default). Photos and videos are shown full screen and never cropped.</p>

<h2>Step 4 – Set night mode</h2>
<p>You probably do not want a bright screen in the bedroom at 2 a.m. In Settings, set the hours for night mode: the screen goes black at minimum brightness during that time and comes back by itself in the morning.</p>

<h2>Step 5 – Plug it in and place it</h2>
<p>Leave the iPad on its charger and put it where people will see it: a shelf, a sideboard, the kitchen counter. While Sana is open the iPad does not go to sleep on its own, so you do not have to change any system setting. If you want to read more about running it all day, see <a href="__LINK_on__">keeping an iPad on all day as a picture frame</a>.</p>

<h2>Optional touches</h2>
<ul>
<li>Show the date and place each photo was taken, in the corner, with the size and color you like.</li>
<li>Use landscape orientation for most family photos; the app shows portrait photos without cropping them.</li>
<li>A simple wooden frame with a mat turns the iPad into something that fits any wall or shelf; see <a href="__LINK_frame__">how to choose a frame for your iPad</a>.</li>
</ul>

<h2>Common questions</h2>
<p><strong>Does it work without internet?</strong> Yes. The photos are on the iPad, so the frame keeps working offline. Only the occasional ad needs a connection.</p>
<p><strong>Is it really free?</strong> Yes. Sana is free and shows a discreet ad bar from time to time during the day, never in night mode.</p>
<p><strong>Can I use an iPhone instead?</strong> Sana is made for iPad only.</p>
""",
    cta_h="Try it on your old iPad",
    cta_p="Sana is free, has no account and keeps your photos on your device.",
    cta_btn="Download on the App Store",
)

PAGES[("vs", "en")] = dict(
    title="Digital picture frame: use an old iPad or buy a ready-made one?",
    desc="An honest comparison between using an old iPad as a digital photo frame and buying a dedicated one: cost, screen, privacy, upkeep and when each makes sense.",
    h1="Old iPad or a ready-made digital picture frame?",
    body="""
<p>If you have an iPad in a drawer, you may be wondering whether to put it to work as a photo frame or to buy a dedicated digital frame. Both are fine; the right answer depends on what you value.</p>

<h2>When an old iPad is the better choice</h2>
<ul>
<li><strong>It costs nothing extra.</strong> You already own the hardware. A photo-frame app such as <a href="__APPSTORE__">Sana</a> is free.</li>
<li><strong>The screen is usually excellent.</strong> iPad displays are sharp and bright, and the aspect ratio suits photos well.</li>
<li><strong>Privacy.</strong> With an app that works on the device, your photos do not need to be sent to a company’s cloud service or to an account.</li>
<li><strong>It stays a normal iPad.</strong> When you want it back, you simply close the app.</li>
</ul>

<h2>When a dedicated frame makes more sense</h2>
<ul>
<li><strong>Size and look.</strong> An iPad is thicker and heavier than a slim dedicated frame, and it needs a cable.</li>
<li><strong>Remote sharing.</strong> Many dedicated frames let relatives send photos by email or an app. With an iPad you can get a similar result with a shared iCloud album, but it takes a minute to set up.</li>
<li><strong>Very old iPads.</strong> If the iPad cannot run iPadOS 15 or later, most current apps will not install on it.</li>
<li><strong>Battery condition.</strong> An iPad that is always plugged in is normal use, but a very worn battery can swell or shorten the life of the device; if it looks puffy, stop using it and replace it.</li>
</ul>

<h2>Quick comparison</h2>
<ul>
<li><strong>Cost:</strong> iPad you already own – no extra cost; dedicated frame – you buy hardware.</li>
<li><strong>Setup:</strong> iPad – install an app and pick an album; dedicated frame – usually pair it with a phone app.</li>
<li><strong>Privacy:</strong> depends on the app or service; with Sana nothing leaves the device.</li>
<li><strong>Look:</strong> iPad – add a stand or frame; dedicated frame – designed to look like a frame.</li>
</ul>

<h2>Our take</h2>
<p>If you already have an iPad that still runs a recent version of iPadOS, try it first. It takes ten minutes and costs nothing. Our <a href="__LINK_how__">step-by-step guide</a> shows how to set it up.</p>
""",
    cta_h="Give your old iPad a second life",
    cta_p="Free, no account, and your photos stay on your device.",
    cta_btn="Download on the App Store",
)

PAGES[("on", "en")] = dict(
    title="Keep an iPad on all day as a picture frame: screen, battery and Guided Access",
    desc="How to keep an iPad on all day as a digital picture frame: stop the screen from sleeping, use night mode, protect the battery and lock it to one app with Guided Access.",
    h1="Keeping an iPad on all day as a picture frame",
    body="""
<p>A picture frame is only useful if it is always on. These are the settings and habits that make an iPad work well as one, day and night.</p>

<h2>Stop the screen from going to sleep</h2>
<p>With the <a href="__APPSTORE__">Sana</a> app open, the iPad does not enter sleep on its own, so you do not need to change anything. If you use another app, go to <em>Settings → Display &amp; Brightness → Auto-Lock</em> and choose <em>Never</em>.</p>

<h2>Lock the iPad to the frame (Guided Access)</h2>
<p>If the iPad will be in a place where people can touch it, use Guided Access: <em>Settings → Accessibility → Guided Access</em>, turn it on, open the photo app and triple-click the top or Home button to start it. This keeps the iPad on the frame until you end the session.</p>

<h2>Use night mode</h2>
<p>A bright screen at night is distracting and wasteful. Sana has a night mode with start and end times: the screen goes black at minimum brightness during that period and returns on its own.</p>

<h2>Take care of the battery</h2>
<ul>
<li>Leaving an iPad on the charger is normal use; iPadOS manages charging for you.</li>
<li>Heat is what wears a battery out. Keep the iPad out of direct sun and do not cover it with a closed case.</li>
<li>Lower the brightness a bit during the day if the room is not very bright; it also keeps the device cooler.</li>
<li>If the iPad becomes hot, or the screen bulges, unplug it and stop using it.</li>
</ul>

<h2>Put it in the right place</h2>
<p>Choose a spot near an outlet, away from the stove or a window with direct sun, with the screen at about eye level. A stand or a wooden frame helps it look like part of the room. For the full setup, see <a href="__LINK_how__">how to turn an old iPad into a digital picture frame</a>.</p>
""",
    cta_h="Set up your iPad frame",
    cta_p="Sana is free, keeps the screen awake while it is open and has a built-in night mode.",
    cta_btn="Download on the App Store",
)

# ------------------------------------------------------------- PORTUGUESE
PAGES[("how", "pt")] = dict(
    title="Como transformar um iPad antigo em porta-retrato digital (passo a passo)",
    desc="Use um iPad antigo como porta-retrato digital: escolha os álbuns, ligue na tomada, mantenha a tela acesa e deixe na estante. Grátis, com o app Sana.",
    h1="Como transformar um iPad antigo em porta-retrato digital",
    body="""
<p>Um iPad que você não usa mais é um ótimo porta-retrato: a tela é nítida, ele já tem Wi-Fi e armazenamento, e mostra as fotos que você já tem. Veja como configurar em uns dez minutos.</p>

<h2>O que você precisa</h2>
<ul>
<li>Um iPad com iPadOS 15 ou mais recente (qualquer iPad que ainda atualize até essa versão serve).</li>
<li>Carregador e uma tomada perto de onde ele vai ficar.</li>
<li>Um suporte, uma capa com apoio ou uma moldura de madeira (opcional, mas faz parecer um porta-retrato de verdade).</li>
<li>Um app gratuito de porta-retrato. Aqui usamos o <a href="__APPSTORE__">Sana</a>, que é grátis.</li>
</ul>

<h2>Passo 1 – Coloque as fotos em um álbum</h2>
<p>Abra o app Fotos e crie um álbum com as imagens que você quer exibir. Um álbum compartilhado do iCloud funciona muito bem: quando alguém da família adiciona uma foto, ela aparece sozinha no porta-retrato.</p>

<h2>Passo 2 – Instale o app</h2>
<p>Baixe o <a href="__APPSTORE__">Sana na App Store</a>. Não há conta para criar e nada é enviado para a internet: o app lê os álbuns que você escolher direto do app Fotos, no próprio aparelho.</p>

<h2>Passo 3 – Escolha álbuns, ordem e tempo</h2>
<p>No Sana, toque duas vezes na tela para abrir as Configurações. Escolha um ou mais álbuns, a ordem (aleatória ou sequencial) e quanto tempo cada foto fica na tela (10 segundos por padrão). Fotos e vídeos aparecem em tela cheia e sem cortes.</p>

<h2>Passo 4 – Configure o modo noturno</h2>
<p>Provavelmente você não quer uma tela clara no quarto às 2 da manhã. Nas Configurações, defina o horário do modo noturno: nesse período a tela fica preta, com brilho mínimo, e volta sozinha de manhã.</p>

<h2>Passo 5 – Ligue na tomada e posicione</h2>
<p>Deixe o iPad no carregador e coloque onde as pessoas vão ver: uma estante, um aparador, o balcão da cozinha. Enquanto o Sana está aberto, o iPad não entra em repouso sozinho, então você não precisa mudar nenhuma configuração do sistema. Para mais detalhes sobre deixá-lo ligado o dia todo, veja <a href="__LINK_on__">como deixar o iPad ligado o dia todo como porta-retrato</a>.</p>

<h2>Toques opcionais</h2>
<ul>
<li>Mostrar a data e o local em que cada foto foi tirada, no canto, com o tamanho e a cor que você preferir.</li>
<li>Usar o iPad na horizontal para a maioria das fotos de família; o app mostra fotos na vertical sem cortá-las.</li>
<li>Uma moldura simples de madeira com passe-partout faz o iPad combinar com qualquer parede ou estante; veja <a href="__LINK_frame__">como escolher a moldura para o seu iPad</a>.</li>
</ul>

<h2>Perguntas frequentes</h2>
<p><strong>Funciona sem internet?</strong> Sim. As fotos estão no iPad, então o porta-retrato funciona offline. Só o anúncio ocasional precisa de conexão.</p>
<p><strong>É mesmo grátis?</strong> Sim. O Sana é grátis e mostra uma barra de anúncio discreta de tempos em tempos durante o dia, nunca no modo noturno.</p>
<p><strong>Dá para usar um iPhone?</strong> O Sana é feito só para iPad.</p>
""",
    cta_h="Experimente no seu iPad antigo",
    cta_p="O Sana é grátis, não pede conta e mantém suas fotos no seu aparelho.",
    cta_btn="Baixar na App Store",
)

PAGES[("vs", "pt")] = dict(
    title="Porta-retrato digital: usar um iPad antigo ou comprar um pronto?",
    desc="Comparação honesta entre usar um iPad antigo como porta-retrato digital e comprar um dedicado: custo, tela, privacidade, manutenção e quando cada um compensa.",
    h1="iPad antigo ou porta-retrato digital pronto?",
    body="""
<p>Se você tem um iPad parado numa gaveta, pode estar na dúvida entre colocá-lo para trabalhar como porta-retrato ou comprar um porta-retrato digital dedicado. Os dois funcionam; a resposta depende do que você valoriza.</p>

<h2>Quando o iPad antigo é a melhor escolha</h2>
<ul>
<li><strong>Não custa nada a mais.</strong> Você já tem o aparelho. Um app de porta-retrato como o <a href="__APPSTORE__">Sana</a> é grátis.</li>
<li><strong>A tela costuma ser excelente.</strong> As telas de iPad são nítidas e brilhantes, e a proporção combina bem com fotos.</li>
<li><strong>Privacidade.</strong> Com um app que funciona no próprio aparelho, suas fotos não precisam ir para a nuvem de uma empresa nem para uma conta.</li>
<li><strong>Continua sendo um iPad.</strong> Quando precisar dele de volta, basta fechar o app.</li>
</ul>

<h2>Quando um porta-retrato dedicado faz mais sentido</h2>
<ul>
<li><strong>Tamanho e aparência.</strong> O iPad é mais grosso e pesado que um porta-retrato fino e precisa de um cabo.</li>
<li><strong>Envio remoto.</strong> Muitos modelos dedicados deixam parentes enviarem fotos por e-mail ou por app. No iPad dá para chegar perto com um álbum compartilhado do iCloud, mas é preciso configurar.</li>
<li><strong>iPads muito antigos.</strong> Se o iPad não roda o iPadOS 15 ou mais recente, a maioria dos apps atuais não instala.</li>
<li><strong>Estado da bateria.</strong> Deixar o iPad sempre na tomada é uso normal, mas uma bateria muito desgastada pode inchar; se a tela estiver levantando, pare de usar e troque a bateria.</li>
</ul>

<h2>Comparação rápida</h2>
<ul>
<li><strong>Custo:</strong> iPad que você já tem – sem custo extra; porta-retrato dedicado – você compra o aparelho.</li>
<li><strong>Configuração:</strong> iPad – instalar um app e escolher um álbum; dedicado – em geral, parear com um app no celular.</li>
<li><strong>Privacidade:</strong> depende do app ou serviço; com o Sana nada sai do aparelho.</li>
<li><strong>Aparência:</strong> iPad – use um suporte ou moldura; dedicado – já nasce com cara de porta-retrato.</li>
</ul>

<h2>Nossa opinião</h2>
<p>Se você já tem um iPad que ainda roda uma versão recente do iPadOS, comece por ele. Leva dez minutos e não custa nada. Nosso <a href="__LINK_how__">passo a passo</a> mostra como configurar.</p>
""",
    cta_h="Dê uma segunda vida ao seu iPad",
    cta_p="Grátis, sem conta, e suas fotos ficam no seu aparelho.",
    cta_btn="Baixar na App Store",
)

PAGES[("on", "pt")] = dict(
    title="Como deixar o iPad ligado o dia todo como porta-retrato: tela, bateria e Acesso Guiado",
    desc="Como manter o iPad ligado o dia todo como porta-retrato digital: evitar que a tela apague, usar o modo noturno, cuidar da bateria e travar no app com o Acesso Guiado.",
    h1="Como deixar o iPad ligado o dia todo como porta-retrato",
    body="""
<p>Um porta-retrato só serve se estiver sempre ligado. Estas são as configurações e os cuidados que fazem o iPad funcionar bem como porta-retrato, de dia e de noite.</p>

<h2>Evite que a tela apague</h2>
<p>Com o app <a href="__APPSTORE__">Sana</a> aberto, o iPad não entra em repouso sozinho, então você não precisa mudar nada. Se usar outro app, vá em <em>Ajustes → Tela e Brilho → Bloqueio Automático</em> e escolha <em>Nunca</em>.</p>

<h2>Trave o iPad no porta-retrato (Acesso Guiado)</h2>
<p>Se o iPad ficar em um lugar onde as pessoas podem tocar nele, use o Acesso Guiado: <em>Ajustes → Acessibilidade → Acesso Guiado</em>, ative, abra o app de fotos e clique três vezes no botão superior ou no botão Início para iniciar. Assim o iPad fica no porta-retrato até você encerrar a sessão.</p>

<h2>Use o modo noturno</h2>
<p>Uma tela clara à noite incomoda e gasta energia à toa. O Sana tem um modo noturno com horário de início e fim: nesse período a tela fica preta, com brilho mínimo, e volta sozinha.</p>

<h2>Cuide da bateria</h2>
<ul>
<li>Deixar o iPad no carregador é uso normal; o iPadOS gerencia a carga para você.</li>
<li>O calor é o que mais desgasta a bateria. Mantenha o iPad longe do sol direto e não o cubra com uma capa fechada.</li>
<li>Reduza um pouco o brilho durante o dia se o ambiente não for muito claro; isso também mantém o aparelho mais frio.</li>
<li>Se o iPad esquentar demais ou a tela estiver estufando, desconecte e pare de usar.</li>
</ul>

<h2>Escolha o lugar certo</h2>
<p>Prefira um ponto perto de uma tomada, longe do fogão ou de uma janela com sol direto, com a tela mais ou menos na altura dos olhos. Um suporte ou uma moldura de madeira ajuda o iPad a parecer parte da decoração. Para o passo a passo completo, veja <a href="__LINK_how__">como transformar um iPad antigo em porta-retrato digital</a>.</p>
""",
    cta_h="Monte o seu porta-retrato de iPad",
    cta_p="O Sana é grátis, mantém a tela acesa enquanto está aberto e tem modo noturno embutido.",
    cta_btn="Baixar na App Store",
)

LABELS = {
    "en": dict(lang="en", locale="en_US", alt_locale="pt_BR", skip="Skip to content",
               nav="Main", home="Home", langname="PT", langhref_home="pt/",
               guides="Guides", privacy="Privacy", priv_href="privacy.html",
               prefix="", up="", brand_href="./", home_href="./",
               footer_home="Home", app="Free iPad app"),
    "pt": dict(lang="pt-BR", locale="pt_BR", alt_locale="en_US", skip="Pular para o conteúdo",
               nav="Principal", home="Início", langname="EN", langhref_home="../",
               guides="Guias", privacy="Privacidade", priv_href="../privacy.html#pt",
               prefix="pt/", up="../", brand_href="./", home_href="./",
               footer_home="Início", app="App grátis para iPad"),
}


def url_for(key, lang):
    en, pt = SLUGS[key]
    return BASE + ("" if lang == "en" else "pt/") + (en if lang == "en" else pt)


def render(key, lang):
    p = PAGES[(key, lang)]
    L = LABELS[lang]
    other = "pt" if lang == "en" else "en"
    en_slug, pt_slug = SLUGS[key]
    me = url_for(key, lang)
    en_url = url_for(key, "en")
    pt_url = url_for(key, "pt")
    body = p["body"].replace("__APPSTORE__", APPSTORE)
    for k, (e, t) in SLUGS.items():
        body = body.replace("__LINK_%s__" % k, e if lang == "en" else t)
    t = html.escape(p["title"], quote=True)
    d = html.escape(p["desc"], quote=True)
    up = L["up"]
    ld = ('{"@context":"https://schema.org","@type":"Article","headline":%s,"description":%s,'
          '"inLanguage":"%s","datePublished":"%s","dateModified":"%s","mainEntityOfPage":"%s",'
          '"author":{"@type":"Person","name":"Gilberto Amaral"},'
          '"publisher":{"@type":"Person","name":"Gilberto Amaral"},'
          '"image":"%sassets/share.png"}') % (
        __import__("json").dumps(p["title"], ensure_ascii=False),
        __import__("json").dumps(p["desc"], ensure_ascii=False),
        L["lang"], DATE, DATE, me, BASE)
    other_href = ("../" if lang == "pt" else "pt/") + (en_slug if lang == "pt" else pt_slug)
    return f"""<!doctype html>
<html lang="{L['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t} | Sana</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{me}">
<link rel="alternate" hreflang="en" href="{en_url}">
<link rel="alternate" hreflang="pt-BR" href="{pt_url}">
<link rel="alternate" hreflang="x-default" href="{en_url}">
<link rel="icon" href="{up}icon.png">
<meta property="og:type" content="article">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{me}">
<meta property="og:image" content="{BASE}assets/share.png">
<meta property="og:locale" content="{L['locale']}">
<meta property="og:locale:alternate" content="{L['alt_locale']}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}assets/share.png">
<link rel="stylesheet" href="{up}assets/style.css">
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<a class="skip" href="#main">{L['skip']}</a>
<header class="topbar"><div class="in">
  <a class="brand" href="{L['brand_href']}"><img src="{up}icon.png" alt="" width="26" height="26">Sana</a>
  <nav aria-label="{L['nav']}"><a href="{L['home_href']}">{L['home']}</a><a class="lang" href="{other_href}" hreflang="{'pt-BR' if lang == 'en' else 'en'}" lang="{'pt-BR' if lang == 'en' else 'en'}">{L['langname']}</a></nav>
</div></header>
<main class="page" id="main">
  <h1>{p['h1']}</h1>
{body}
  <div class="guide-cta">
    <h2>{p['cta_h']}</h2>
    <p>{p['cta_p']}</p>
    <p><a class="btn primary" href="{APPSTORE}">{p['cta_btn']}</a></p>
  </div>
</main>
<footer><div class="wrap"><span class="grow">© 2026 Gilberto Amaral</span><a href="{L['home_href']}">{L['footer_home']}</a><a href="{L['priv_href']}">{L['privacy']}</a></div></footer>
</body>
</html>
"""


for key in SLUGS:
    for lang in ("en", "pt"):
        en_slug, pt_slug = SLUGS[key]
        path = ROOT + ("" if lang == "en" else "pt/") + (en_slug if lang == "en" else pt_slug)
        with open(path, "w", encoding="utf-8") as f:
            f.write(render(key, lang))
        print("wrote", path)
