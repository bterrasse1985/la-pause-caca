from pathlib import Path
from html import escape
import re

BASE='https://bterrasse1985.github.io/la-pause-caca/'
NAV=[('index.html','Jouer'),('qui-sommes-nous.html','Qui sommes-nous ?'),('contact.html','Contact'),('mentions-legales.html','Mentions légales'),('confidentialite.html','Confidentialité et cookies'),('avertissement.html','Avertissement'),('plan-du-site.html','Plan du site')]
CSS='''<style>:root{color-scheme:light}*{box-sizing:border-box}body{margin:0;background:#fff9ee;color:#24233b;font:16px/1.7 system-ui,-apple-system,Segoe UI,sans-serif}a{color:#5741cb}header,main,footer{max-width:820px;margin:auto;padding:22px}header{display:flex;justify-content:space-between;align-items:center;gap:15px;flex-wrap:wrap}header a{font-weight:900;text-decoration:none}main{background:white;border:1px solid #eee8f3;border-radius:24px;padding:clamp(20px,5vw,42px);margin-top:12px;box-shadow:0 15px 35px #31215d12}h1{font-size:clamp(29px,6vw,43px);line-height:1.2}h2{margin-top:27px;font-size:22px}p,li{max-width:75ch}footer{display:flex;flex-wrap:wrap;gap:10px 18px;font-size:13px;color:#676179}footer a{color:#5142b2}.muted{color:#706b7c}.notice{background:#fff3d6;padding:15px 18px;border-radius:12px}.cookie-settings{position:fixed;bottom:10px;right:10px;border:1px solid #ddd4f0;border-radius:20px;padding:8px 12px;background:#fff;color:#5142b2;cursor:pointer;z-index:1000}.consent-panel{position:fixed;z-index:1001;bottom:16px;left:50%;transform:translateX(-50%);width:min(94%,560px);padding:18px;background:#fff;border:2px solid #dcd5f4;border-radius:18px;box-shadow:0 20px 60px #17103644}.consent-panel[hidden]{display:none}.consent-actions{display:flex;gap:12px;flex-wrap:wrap}.consent-actions button{border:0;border-radius:12px;padding:12px 18px;cursor:pointer;font-weight:800}.accept{background:#5a40dc;color:white}.reject{background:#eeeaf8;color:#30215b}input,textarea{width:100%;padding:12px;border:1px solid #ddd;border-radius:8px;font:inherit}label{display:block;margin-top:12px;font-weight:700}</style>'''
CONSENT='''<script>
(function(){
  // Google Analytics est désactivé tant que son identifiant n'est pas renseigné.
  const GA4_ID='G-ESKSNJE6YM'; // À remplacer par l'ID G-XXXXXXXXXX propre à La Pause Caca.
  const KEY='pausecaca-analytics-consent';
  const read=()=>{try{return localStorage.getItem(KEY)}catch(e){return null}};
  const write=v=>{try{localStorage.setItem(KEY,v)}catch(e){}};
  function start(){
    if(!/^G-[A-Z0-9]+$/.test(GA4_ID)||document.getElementById('pause-ga'))return;
    window.dataLayer=window.dataLayer||[];
    window.gtag=function(){dataLayer.push(arguments)};
    gtag('js',new Date());gtag('config',GA4_ID);
    const tag=document.createElement('script');tag.id='pause-ga';tag.async=true;
    tag.src='https://www.googletagmanager.com/gtag/js?id='+GA4_ID;
    document.head.appendChild(tag);
  }
  function revoke(){
    if(/^G-[A-Z0-9]+$/.test(GA4_ID))window['ga-disable-'+GA4_ID]=true;
    for(const part of document.cookie.split(';')){
      const n=part.split('=')[0].trim();
      if(n==='_ga'||n.startsWith('_ga_')){
        for(const path of ['/','/la-pause-caca/'])document.cookie=n+'=;Max-Age=0;path='+path+';SameSite=Lax';
      }
    }
  }
  function init(){
    if(document.getElementById('pause-consent-panel'))return;
    const btn=document.createElement('button');btn.type='button';btn.className='cookie-settings';btn.textContent='⚙️ Gestion des cookies';
    const panel=document.createElement('section');panel.id='pause-consent-panel';panel.className='consent-panel';panel.setAttribute('aria-label','Choix des cookies');
    panel.innerHTML='<strong>Vos choix de confidentialité</strong><p>Autorisez-vous Google Analytics à mesurer la fréquentation ? Les statistiques sont facultatives. Vous pouvez modifier votre choix à tout moment. <a href="confidentialite.html">En savoir plus</a>.</p><div class="consent-actions"><button type="button" class="accept" id="pause-accept">Accepter</button><button type="button" class="reject" id="pause-reject">Refuser</button></div>';
    document.body.append(btn,panel);
    const show=()=>{panel.hidden=false};btn.addEventListener('click',show);
    panel.querySelector('#pause-accept').onclick=()=>{write('yes');panel.hidden=true;start()};
    panel.querySelector('#pause-reject').onclick=()=>{write('no');revoke();panel.hidden=true;location.reload()};
    if(read()==='yes'){panel.hidden=true;start()}else if(read()==='no')panel.hidden=true;
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
</script>'''
PAGES={
'qui-sommes-nous.html':('Qui sommes-nous ? | La Pause Caca','Découvrez La Pause Caca, le quiz quotidien de culture générale à faire en trois minutes.', '''<p><strong>La Pause Caca</strong>, c’est une idée simple : profiter d’une courte pause pour apprendre quelque chose, avec humour et sans prise de tête.</p><h2>Notre concept</h2><p>Un quiz de 20 questions, un chrono de trois minutes, des explications après chaque réponse et des défis à partager avec ses amis.</p><h2>Notre approche</h2><p>La culture générale doit être accessible, amusante et stimulante. Le jeu est gratuit et ne nécessite pas de créer un compte. Les résultats et préférences sont conservés localement sur votre appareil.</p><h2>Améliorer le jeu</h2><p>Vous avez repéré une question imprécise ou souhaitez suggérer un thème ? Utilisez la <a href="contact.html">page Contact</a>.</p>'''),
'contact.html':('Contact | La Pause Caca','Contacter La Pause Caca, signaler une erreur dans une question ou proposer une idée.', '''<p>Une question, une suggestion ou une erreur à signaler ? Votre retour nous aide à améliorer le jeu.</p><div class="notice"><strong>Adresse de contact à renseigner avant publication :</strong> <code>[EMAIL_DE_CONTACT]</code>.</div><p>Pour le moment, aucun formulaire ne collecte de données sur ce site. Une fois votre adresse de contact ajoutée, les visiteurs pourront vous écrire directement.</p><p><a href="index.html">← Retour au jeu</a></p>'''),
'mentions-legales.html':('Mentions légales | La Pause Caca','Informations légales concernant le site La Pause Caca et son hébergement.', '''<div class="notice"><strong>À compléter avant publication :</strong> les informations ci-dessous sont des champs à renseigner, pas des coordonnées vérifiées.</div><h2>Éditeur du site</h2><p>Nom ou dénomination : <strong>[NOM OU RAISON SOCIALE]</strong><br>Statut et coordonnées obligatoires selon la situation de l’éditeur : <strong>[À COMPLÉTER]</strong><br>Contact : <strong>[EMAIL_DE_CONTACT]</strong></p><h2>Directeur de publication</h2><p><strong>[NOM DU RESPONSABLE]</strong></p><h2>Hébergement</h2><p>Site prévu pour un hébergement sur GitHub Pages, service de GitHub, Inc. Les informations de l’hébergeur doivent être confirmées lors de la mise en ligne définitive.</p><h2>Propriété intellectuelle</h2><p>Les textes, le code et les éléments graphiques originaux du site sont protégés dans les conditions prévues par la législation applicable. Toute utilisation doit respecter les droits des titulaires concernés.</p><h2>Responsabilité</h2><p>Les questions sont proposées à des fins ludiques et pédagogiques. Malgré le soin apporté à leur préparation, des erreurs peuvent subsister. Signalez-les via la <a href="contact.html">page Contact</a>.</p>'''),
'confidentialite.html':('Confidentialité et cookies | La Pause Caca','Découvrez le stockage local, les statistiques facultatives et la gestion des cookies sur La Pause Caca.', '''<h2>Qui traite les données ?</h2><p>Responsable du site : <strong>[NOM OU RAISON SOCIALE À COMPLÉTER]</strong>. Contact : <strong>[EMAIL_DE_CONTACT]</strong>.</p><h2>Jeu sans compte</h2><p>Le jeu ne nécessite aucune inscription. Votre appareil peut enregistrer localement vos préférences de difficulté, vos résultats, vos séries de jours et l’historique des questions déjà jouées afin de permettre les fonctionnalités du jeu. Ces informations ne sont pas transmises à un serveur du jeu par le code fourni.</p><h2>Statistiques facultatives</h2><p>Le code prévoit une connexion à Google Analytics, mais elle reste <strong>désactivée tant qu’un identifiant de mesure spécifique au site n’a pas été configuré</strong>. Si elle est activée ultérieurement, le chargement de Google Analytics ne doit intervenir qu’après votre accord. Google peut alors traiter des données de navigation et utiliser des cookies de mesure d’audience.</p><h2>Accepter, refuser ou retirer votre accord</h2><p>Vous pouvez accepter ou refuser les statistiques et rouvrir votre choix à tout moment grâce au bouton « Gestion des cookies » disponible sur chaque page. Le refus empêche le chargement du suivi facultatif. Le retrait du consentement désactive les nouveaux appels et tente d’effacer les cookies Google Analytics accessibles au site.</p><h2>Publicité</h2><p>Les zones publicitaires visibles dans le prototype sont des emplacements réservés. Aucune publicité AdSense n’est activée dans cette version. Une mise à jour de cette politique et du dispositif de consentement sera nécessaire avant toute activation publicitaire.</p><h2>Services externes</h2><p>L’hébergeur technique peut traiter des informations nécessaires à la fourniture du site. Pour en savoir plus sur les pratiques de Google, consultez sa <a href="https://policies.google.com/privacy" rel="noopener noreferrer" target="_blank">politique de confidentialité</a>.</p><h2>Vos demandes</h2><p>Pour toute question relative à la protection des données, contactez <strong>[EMAIL_DE_CONTACT]</strong>. Les informations concernant les droits applicables et les durées de conservation devront être complétées selon la configuration réelle du site.</p>'''),
'avertissement.html':('Avertissement | La Pause Caca','Précisions sur les questions, les scores et le caractère pédagogique du quiz La Pause Caca.', '''<h2>Un jeu pédagogique</h2><p>La Pause Caca est un jeu de culture générale destiné au divertissement et à l’apprentissage. Les scores et les classements personnels n’ont aucune valeur de certification scolaire ou professionnelle.</p><h2>Exactitude des réponses</h2><p>Les questions et explications sont préparées avec soin, mais peuvent comporter des imprécisions ou devenir obsolètes. Certains sujets nécessitent un contexte historique ou scientifique plus nuancé que ne le permet un quiz chronométré.</p><h2>Temps de jeu</h2><p>Le chronomètre et les points sont des mécanismes ludiques. Faites une pause si vous en avez besoin et ne jouez pas dans une situation qui demande votre attention.</p><h2>Questions à signaler</h2><p>Vous pouvez proposer une correction via la <a href="contact.html">page Contact</a>.</p>'''),
'plan-du-site.html':('Plan du site | La Pause Caca','Retrouvez le quiz et les pages d’information de La Pause Caca.', '<p>Retrouvez facilement toutes les rubriques du site.</p><ul>'+''.join('<li><a href="'+f+'">'+escape(label)+'</a></li>' for f,label in NAV)+'</ul>')
}
def footer():return '<footer class="site-legal-footer" aria-label="Informations du site">'+''.join('<a href="'+f+'">'+escape(label)+'</a>' for f,label in NAV)+'</footer>'
def build_page(filename,title,description,body):
 canonical=BASE+filename
 return '<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+escape(title)+'</title><meta name="description" content="'+escape(description,quote=True)+'"><meta name="robots" content="index,follow"><link rel="canonical" href="'+canonical+'">'+CSS+'</head><body><header><a href="index.html">💩 La Pause Caca</a><a href="index.html">🚽 Jouer maintenant</a></header><main><h1>'+escape(title.split(' | ')[0])+'</h1>'+body+'</main>'+footer()+CONSENT+'</body></html>'
for f,(title,desc,body) in PAGES.items():Path(f).write_text(build_page(f,title,desc,body),encoding='utf-8')
# Patch existing game minimally: keep existing game JS and styling intact.
index=Path('index.html')
if not index.exists():raise SystemExit('index.html absent: place the current game in repository root first')
s=index.read_text(encoding='utf-8')
if 'class="site-legal-footer"' not in s:
    # Replace existing footer if present, otherwise insert before closing main.
    foot=footer()
    if re.search(r'<footer\b[^>]*>.*?</footer>',s,re.S|re.I):
        s=re.sub(r'<footer\b[^>]*>.*?</footer>',lambda _:foot,s,count=1,flags=re.S|re.I)
    else:s=s.replace('</main>',foot+'</main>',1)
if '/* pausecaca-legal-footer */' not in s:
    s=s.replace('</style>','/* pausecaca-legal-footer */ .site-legal-footer{max-width:800px;margin:25px auto;padding:16px;display:flex;flex-wrap:wrap;justify-content:center;gap:10px 18px;font-size:13px}.site-legal-footer a{color:#5741cb}.cookie-settings{position:fixed;bottom:10px;right:10px;border:1px solid #ddd4f0;border-radius:20px;padding:8px 12px;background:#fff;color:#5142b2;cursor:pointer;z-index:1000}.consent-panel{position:fixed;z-index:1001;bottom:16px;left:50%;transform:translateX(-50%);width:min(94%,560px);padding:18px;background:#fff;border:2px solid #dcd5f4;border-radius:18px;box-shadow:0 20px 60px #17103644}.consent-panel[hidden]{display:none}.consent-actions{display:flex;gap:12px;flex-wrap:wrap}.consent-actions button{border:0;border-radius:12px;padding:12px 18px;cursor:pointer;font-weight:800}.accept{background:#5a40dc;color:white}.reject{background:#eeeaf8;color:#30215b}</style>',1)
# Replace the earlier prototype consent script, but never touch game logic.
if 'function consentUI(){' in s:
    s=re.sub(r'<script>\s*// Renseigner l\'ID G-XXXXXXXXXX.*?</script>',lambda _:CONSENT,s,count=1,flags=re.S)
elif 'const CONSENT_KEY' in s:
    raise SystemExit('Un autre script de consentement est présent : vérifier manuellement avant de le remplacer.')
elif 'pausecaca-analytics-consent' not in s:
    s=s.replace('</body>',CONSENT+'</body>',1)
# Clean title/description; add canonical for final GitHub Pages URL.
if not re.search(r'<link\b[^>]*rel=["\']canonical',s,re.I):
    s=s.replace('</head>','<link rel="canonical" href="'+BASE+'"></head>',1)
index.write_text(s,encoding='utf-8')
# Sitemap and robots: only existing URLs.
from xml.sax.saxutils import escape as xml_escape
urls=[BASE]+[BASE+f for f in PAGES]
Path('sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+xml_escape(u)+'</loc></url>\n' for u in urls)+'</urlset>\n',encoding='utf-8')
Path('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'sitemap.xml\n',encoding='utf-8')
print('Pages, navigation, consentement, sitemap et robots préparés.')
