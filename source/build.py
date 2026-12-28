"""Construit le site dans dist/ (version en ligne) et apercu.html (un seul fichier à ouvrir)."""
import json,os,re,shutil,base64,html
from datetime import date
from PIL import Image
from data import *
NOM='Pour le Bonheur des Loulous'
JOUR='2026-12-27'
DEMO=True  # True : non indexé par Google tant que l'association n'a pas validé. Passer à False pour la mise en ligne officielle.
BASE='https://jlshop06.github.io/pour-le-bonheur-des-loulous' if DEMO else 'https://pourlebonheurdesloulous.fr'
RACINE='/pour-le-bonheur-des-loulous/' if DEMO else '/'
paw=json.load(open('paw.json'))
css=open('site.css').read();js=open('site.js').read()
E=html.escape
def dim(n):
    return Image.open(f'img/{n}.webp').size
def img(n,alt,lazy=True,extra=''):
    w,h=dim(n)
    return f'<img src="IMG/{n}.webp" alt="{E(alt)}" width="{w}" height="{h}"'+(' loading="lazy"' if lazy else ' fetchpriority="high"')+f' {extra}>'
GEN={'chien':{'m':'Chien mâle','f':'Chienne'},'chat':{'m':'Chat mâle','f':'Chatte','p':'Chatonnes'},'lapin':{'p':'Lapins nains'}}
def genre(a):return GEN[a['e']][a['g']]
def carte(a):
    age=', '.join(x for x in(genre(a),a['age'],a['kg']) if x)
    return f'''<li data-espece="{a['e']}" data-chien="{a['chien']}" data-chat="{a['chat']}" data-enfants="{a['enf']}"><a class="loulou" href="@loulous/{a['s']}">{img(a['im'][0],f"{a['n']}, {genre(a).lower()} à l’adoption dans le 06")}<b>{a['n']}</b><span class="age">{age}</span><span class="car">{a['c']}</span><span class="verif"></span></a></li>'''
def mail(sujet=''):
    q='?subject='+sujet.replace(' ','%20').replace('’','%E2%80%99').replace('é','%C3%A9') if sujet else ''
    return f'<div class="mail"><a href="mailto:{MAIL}{q}">{MAIL}</a><button class="btn vide" type="button" data-copie="{MAIL}">Copier l’adresse</button></div>'
EXT='target="_blank" rel="noopener"'

# ---------- Patte de l'accueil : la vraie forme du logo, cinq vrais loulous
ordre=[('cayenne','Cayenne'),('balou','Balou'),('xena','Xena'),('falko','Falko'),('betsy','Betsy')]
def patte():
    o='<svg class="patte" viewBox="34 42 212 214" role="group" aria-label="Cinq loulous à l’adoption, dans l’empreinte du logo"><defs>'
    for i,s in enumerate(paw['shapes']):o+=f'<clipPath id="c{i}"><path d="{s["d"]}"/></clipPath>'
    o+='</defs>'
    for i,((k,n),s) in enumerate(zip(ordre,paw['shapes'])):
        x,y,w,h=s['b'];lw=len(n)*4+8;cx=x+w/2;cy=y+h-(3 if i<4 else 9)
        o+=f'<a href="@loulous/{k}" aria-label="Voir la fiche de {n}"><g clip-path="url(#c{i})"><image href="IMG/patte-{k}.webp" x="{x-.5}" y="{y-.5}" width="{w+1}" height="{h+1}" preserveAspectRatio="xMidYMid slice"/></g><path class="bord" d="{s["d"]}"/><rect x="{cx-lw/2:.1f}" y="{cy-6:.1f}" width="{lw:.1f}" height="12" rx="5"/><text x="{cx:.1f}" y="{cy+2.4:.1f}">{n}</text></a>'
    return o+'</svg>'
marque='<svg viewBox="34 42 212 214" aria-hidden="true">'+''.join(f'<path d="{s["d"]}"/>' for s in paw['shapes'])+'</svg>'
def by(s):return next(a for a in A if a['s']==s)
def faq(l):return ''.join(f'<details><summary>{q}</summary><p>{r}</p></details>' for q,r in l)

FBK='https://www.facebook.com/'
PART=[('Magasins et école',[('Maxi Zoo La Trinité','https://www.maxizoo.fr/stores/maxi-zoo-la-trinite/'),('Intermarché Super Cantaron',''),('Auchan Nice La Trinité',''),('Spar de l’Escarène',FBK+'profile.php?id=100057314445356'),('Gamm Vert Contes','https://www.gammvert.fr/magasins/magasin-de-contes'),('EDHEC Business School','https://www.edhec.edu/fr')]),
('Protection animale',[('The Animal House Rescue (île Maurice)',FBK+'profile.php?id=100093077014810'),('Agir pour les chiens de l’île Maurice',FBK+'agirpourleschiensdelilemaurice'),('Pet Alert 06',FBK+'Pet.Alert.Fr.06'),('Collectif Urgence NAC','https://www.instagram.com/collectif.urgence.nac'),('Aslan 06',''),('ARPA',''),('Solidarité Animaux en Détresse 06','')]),
('Éducation et bien-être',[('Good Educ','https://www.gooneduc.com/'),('SOS Educ Chien, à Levens','https://www.instagram.com/soseducchien06'),('Secret Animal',FBK+'profile.php?id=61561675823252'),('P’tite Bulle de Poils, toilettage à Nice','')]),
('Vie locale',[('Passer’Elles des Paillons','https://www.instagram.com/passerellesdespaillons'),('L’Écho du Paillon','')])]
SENIORS=[('nova','Nova','Nova, vieille chatte tigrée, sur une couverture','Recueillie en décembre à Blausasc, boiteuse et très faible. Diabétique, elle reçoit de l’insuline chaque jour. Elle a passé Noël au chaud.'),
('jack','Jack','Jack, vieux chien marron et blanc, assis chez le vétérinaire','Ce papy cardiaque vient de la fourrière. Son traitement est au maximum, mais il garde très bon appétit.'),
('lulu','Lulu, 12 ans','Lulu, petite chienne noire, couchée avec un bandage à la patte','Abandonnée et négligée, elle est gravement malade. Adorable, elle savoure toute l’attention qu’on lui donne.'),
('whisky','Whisky, 15 ans','Whisky, vieux chien fauve en manteau écossais, sur une couverture','Croisé pinscher, soigné pour un cancer. Une bénévole a poussé les murs pour l’accueillir.'),
('funky','Funky, 17 ans','Patte du logo, en attendant la photo de Funky','Ce doyen a été recueilli au décès de sa maîtresse. Il finit sa vie en famille, en douceur.'),
('leo','Léo, 11 ans','Léo, chat noir à poil long, assis dans une maison','Ce chat diabétique a été recueilli au décès de son maître. Il est maintenant en famille, au calme.'),
('guizmo','Guizmo, 16 ans','Guizmo, chat noir, assis dans son panier','Il fait partie de 14 chats sauvés d’un coup, quand leur maître est entré en maison de retraite. Il finit sa vie en famille, en douceur.'),
('titi','Titi Roux','Titi Roux, chat roux à l’oreille abîmée','Il a environ 12 ans. Des années de rue à Drap l’ont laissé avec une patte infirme et une oreille abîmée. Porteur du FIV, il passe enfin l’hiver au chaud.'),
('griotte','Griotte, 15 ans','Griotte, teckel à poil long, chez la toiletteuse','Cette mamie teckel nous a été confiée quand sa maîtresse est entrée en maison de retraite. Elle a déjà une marraine ou un parrain.'),
]
P={}  # slug: (title, description, contenu, [faq])
P['']=('Adopter un chien ou un chat (06) | Pour le Bonheur des Loulous',
'Association de protection animale à Drap (06), sans refuge : chiens, chats et NAC à adopter, accueillis en familles d’accueil dans les Alpes-Maritimes.',
f'''<section class="hero mimosa"><div class="w"><div><h1>Ils cherchent une famille pour la vie</h1>
<p>Chiens, chats et NAC (lapins, rongeurs, oiseaux) sauvés de l’abandon, de la maltraitance ou de la rue. Ils attendent leur adoption chez nos familles d’accueil, dans les Alpes-Maritimes.</p>
<div class="actions"><a class="btn" href="@adopter">Voir les loulous à adopter</a><a class="btn vide" href="@famille-d-accueil">Devenir famille d’accueil</a></div></div>{patte()}</div></section>
<section class="bande"><div class="w"><div class="entete"><h2>Ils attendent leur famille</h2><p class="intro" style="margin:0">Un caractère, une histoire, un foyer idéal : tout est sur leur fiche.</p></div>
<ul class="loulous">{''.join(carte(by(s)) for s in('willy','birdy-bianca','cayenne','perle'))}</ul>
<div class="actions"><a class="btn" href="@adopter">Voir toutes les fiches</a></div></div></section>
<section class="bande nuit"><div class="w deux"><div><h2>Pas de refuge, pas de box&nbsp;: une maison</h2>
<p class="intro">Nous sommes une association de bénévoles. Nos protégés vivent en famille d’accueil : ils restent dans un foyer, entourés et bien traités, et reprennent confiance en l’humain avant de trouver leur famille.</p>
<p>Sans familles d’accueil, nous ne pouvons pas sauver d’animaux. Nous fournissons le matériel et la nourriture, et nous prenons en charge les frais vétérinaires jusqu’à l’adoption.</p>
<div class="actions"><a class="btn" href="@famille-d-accueil">Devenir famille d’accueil</a><a class="btn vide" href="@association">Découvrir l’association</a></div></div>
<figure>{img('balou-large','Balou, chat tigré, allongé sur un fauteuil bleu')}<figcaption>Balou, 5 ans, n’aime pas rester seul. <a href="@loulous/balou">Voir sa fiche</a></figcaption></figure></div></section>
<section class="bande"><div class="w deux"><figure>{img('zelda','Zelda allongée sur le sable, dans sa famille, après son opération')}<figcaption>Zelda dans sa famille, après l’opération.</figcaption></figure>
<div><h2>Zelda, d’une plage de l’île Maurice au foyer de son vétérinaire</h2><p class="intro">Abandonnée toute petite sur une plage, Zelda est arrivée en France en boitant. La radio a révélé une ancienne fracture du fémur.</p>
<p>Le vétérinaire qui l’a soignée est tombé sous son charme. Il a demandé à la garder chez lui le temps de sa convalescence… et elle n’en est jamais repartie.</p><div class="actions"><a class="btn vide" href="@adoptes">Lire les histoires d’adoption</a></div></div></div></section>
<section class="bande mimosa"><div class="w"><h2>Quatre façons de les aider</h2><ul class="lignes">
<li><h3>Donner</h3><p>30 € paient une séance d’éducation, 100 € la stérilisation d’une chatte errante.</p><a class="btn" href="@aider">Faire un don</a></li>
<li><h3>Parrainer</h3><p>Une dizaine d’animaux âgés ou malades sont à notre charge pour toute leur vie. Aidez-en un.</p><a class="btn" href="@parrainage">Parrainer un loulou</a></li>
<li><h3>Accueillir</h3><p>Ouvrez votre porte à un chien ou à un chat jusqu’à son adoption. Les frais sont pour nous.</p><a class="btn" href="@famille-d-accueil">Devenir famille d’accueil</a></li>
<li><h3>Donner de son temps</h3><p>Collectes en magasin, stands, visites avant et après adoption : même une fois par mois.</p><a class="btn" href="@benevole">Devenir bénévole</a></li></ul></div></section>
<section class="bande"><div class="w deux haut"><div><h2>Vos questions</h2><p class="intro">Il manque une réponse ? Écrivez-nous, un bénévole vous répondra.</p><div class="actions"><a class="btn vide" href="@contact">Nous contacter</a></div></div><div>{faq(FAQ)}</div></div></section>''',FAQ)

P['adopter']=('Chiens, chats et NAC à adopter dans le 06 | Loulous',
f'Les {len(A)} fiches de nos loulous à adopter dans les Alpes-Maritimes : caractère, santé, entente avec chiens, chats et enfants, questionnaire d’adoption.',
f'''<section class="page"><div class="w"><h1>Nos loulous à l’adoption</h1><p class="intro" style="margin-bottom:32px">Dites-nous qui vit déjà chez vous : nous masquons les loulous qui ne s’y sentiraient pas bien.</p>
<form class="filtres" id="filtres"><fieldset><legend>Je cherche</legend><div class="choix">{''.join(f'<label><input type="radio" name="espece" value="{v}"{" checked" if not v else ""}><span>{t}</span></label>' for v,t in(('','Tous'),('chien','Un chien'),('chat','Un chat'),('lapin','Un NAC')))}</div></fieldset>
<fieldset><legend>À la maison, j’ai déjà</legend><div class="choix">{''.join(f'<label><input type="checkbox" value="{v}"><span>{t}</span></label>' for v,t in(('chien','Un chien'),('chat','Un chat'),('enfants','De jeunes enfants')))}</div></fieldset><p class="compte" id="compte" aria-live="polite">{len(A)} fiches</p></form>
<ul class="loulous" id="liste">{''.join(carte(a) for a in A)}</ul><p id="vide" class="intro" hidden>Aucune fiche ne correspond pour l’instant. Écrivez-nous à {MAIL} : de nouveaux loulous arrivent régulièrement.</p></div></section>
<section class="bande ciel"><div class="w"><h2>Comment se passe une adoption</h2><ol class="etapes"><li><h3>Le questionnaire</h3><p>Vous remplissez en ligne le questionnaire indiqué sur la fiche. Il nous présente votre foyer et votre rythme de vie.</p></li><li><h3>La rencontre</h3><p>Si votre foyer correspond aux besoins de l’animal, nous vous contactons pour organiser une rencontre.</p></li><li><h3>L’adoption</h3><p>Nous vous remettons les certificats d’engagement et de santé, puis nous prenons des nouvelles.</p></li></ol><p style="margin-top:28px">Nous répondons à tout le monde, et en priorité à ceux qui ont bien lu la fiche et remplissent les conditions d’adoption.</p>
<div class="actions"><a class="btn" href="{FC}" {EXT}>Questionnaire pour un chien</a><a class="btn" href="{FT}" {EXT}>Questionnaire pour un chat</a><a class="btn vide" href="@conseils">Préparer son arrivée</a></div></div></section>''',[])

OUI={'oui':'Oui','non':'Non','?':'À vérifier avec nous'}
for a in A:
    pl=a['g']=='p';form={'chien':FC,'chat':FT}.get(a['e'])
    u=f"{BASE}/loulous/{a['s']}"
    enf=OUI[a['enf']] if a['enf']!='non' else 'Non' if a['s']=='perle' else 'Non, pas de jeunes enfants'
    titre=f"{a['n']}, {genre(a).lower()}{'' if a['s']=='vanilla-cookie' else ' de '+a['age']} à adopter (06)"
    cta=(f'<a class="btn" href="{form}" {EXT}>Remplir le questionnaire</a>' if form else f'<a class="btn" href="mailto:{MAIL}?subject=Adoption%20Vanilla%20et%20Cookie">Écrire à l’association</a><a class="btn vide" href="'+MSG+f'" {EXT}>Écrire sur Messenger</a>')
    intro=(f'Le questionnaire est obligatoire avant toute rencontre. Si votre foyer correspond, nous vous contactons.' if form else f'Écrivez-nous à {MAIL} en nous présentant votre foyer.')
    P['loulous/'+a['s']]=(titre+' | Loulous',f"{a['n']}, {genre(a).lower()}, {a['age']} : {a['c'][0].lower()+a['c'][1:]}. À adopter dans les Alpes-Maritimes avec l’association Pour le Bonheur des Loulous.",
f'''<div class="w"><p class="fil"><a href="@adopter">Tous les loulous à adopter</a></p><article class="fiche"><div class="photos">{''.join(img(n,f"{a['n']}, {genre(a).lower()} à adopter"+(' (deuxième photo)' if i else ''),bool(i)) for i,n in enumerate(a['im']))}</div>
<div><h1>{a['n']}</h1><p>{', '.join(x for x in(genre(a),a['age'],a['kg']) if x)}</p>{''.join(f'<p>{t}</p>' for t in a['t'])}
<h2>Entente</h2><dl class="entente"><div><dt>Chiens</dt><dd>{OUI[a['chien']]}</dd></div><div><dt>Chats</dt><dd>{OUI[a['chat']]}</dd></div><div><dt>Enfants</dt><dd>{enf}</dd></div></dl>
<h2>{'Leur' if pl else 'Son'} foyer idéal</h2><ul>{''.join(f'<li>{v}</li>' for v in a['v'])}</ul>
<h2>{'Leur' if pl else 'Sa'} santé</h2><ul class="sante">{''.join(f'<li>{v}</li>' for v in a['sante'])}</ul>
<div class="appel"><h2 style="margin-top:0">Adopter {a['n']}</h2><p>{intro} {a['f']}{' '+CERT if a['e']!='lapin' else ''}</p><div class="actions">{cta}</div></div>
<div class="actions"><a class="btn vide" href="https://www.facebook.com/sharer/sharer.php?u={u}" {EXT}>Partager sur Facebook</a><button class="btn vide" type="button" data-copie="{u}">Copier le lien</button></div>
<p class="petit" style="margin-top:22px">Annonce {a['maj']}. {'Demandez-nous si '+a['n']+' est toujours à l’adoption. ' if a.get('vieux') else ''}L’âge est celui indiqué à cette date.</p></div></article></div>''',[])

P['famille-d-accueil']=('Devenir famille d’accueil pour chien ou chat (06) | Loulous',
'Accueillez un chien ou un chat jusqu’à son adoption dans les Alpes-Maritimes. Nourriture, matériel et frais vétérinaires pris en charge par l’association.',
f'''<section class="mimosa page"><div class="w deux"><div><h1>Ouvrez votre porte à un loulou</h1><p class="intro">Être famille d’accueil, c’est permettre à un chien ou à un chat de sortir de la rue ou de la maltraitance, et de vivre dans une famille jusqu’à son adoption.</p><div class="actions"><a class="btn" href="mailto:{MAIL}?subject=Devenir%20famille%20d%27accueil">Proposer mon foyer</a></div></div>{img('betsy-2','Betsy, jeune chienne, couchée sur un canapé dans sa famille d’accueil',False)}</div></section>
<section class="bande"><div class="w deux haut"><div><h2>Ce que nous apportons</h2><ul class="texte"><li>La nourriture</li><li>La litière</li><li>Le matériel : gamelles, griffoirs, harnais et laisses pour les chiens…</li><li>Les frais vétérinaires, jusqu’à l’adoption</li></ul></div><div><h2>Ce que vous apportez</h2><ul><li>Un foyer et de l’affection</li><li>Les repas et l’attention du quotidien</li><li>La socialisation, pas à pas</li><li>Les visites chez le vétérinaire si nécessaire</li></ul></div></div></section>
<section class="bande ciel"><div class="w"><h2>L’accueil longue durée</h2><p class="intro">Certains animaux ne sont pas adoptables, à cause de leur âge ou de leur santé.</p><p>Beaucoup arrivent quand leur maître entre en maison de retraite. Nous cherchons des foyers pour ces vieux chiens et ces vieux chats.</p><p>Pour eux, nous proposons un contrat FALD, « famille d’accueil longue durée ». L’animal vit chez vous, et l’association reste engagée toute sa vie : nourriture adaptée, litière pour les chats et tous les frais vétérinaires nécessaires.</p><div class="actions"><a class="btn vide" href="@parrainage">Ces animaux peuvent aussi être parrainés</a></div></div></section>
<section class="bande nuit"><div class="w"><h2>Une question, un doute ?</h2><p class="intro">Racontez-nous votre logement, vos animaux et vos disponibilités.</p>{mail()}</div></section>''',[])

T=[('10 €','Un vermifuge'),('25 €','Une journée de pension simple'),('30 €','Une séance d’éducation'),('40 €','Une journée de pension éducative'),('80 €','Une nourriture spécifique pour chat (hypoallergénique ou rénale)'),('100 €','La stérilisation d’une chatte errante'),('120 €','Le bilan comportemental d’un chien à son arrivée'),('150 €','Les tests FIV et FeLV et le bilan sanguin d’un chat'),('200 €','Le minimum pour soigner un chat errant blessé'),('750 €','Un mois de pension simple')]
P['aider']=('Faire un don à une association animale du 06 | Loulous',
'Dons HelloAsso, PayPal ou Teaming, matériel, parrainage, bénévolat : toutes les façons d’aider les chiens et chats de Pour le Bonheur des Loulous (06).',
f'''<section class="page"><div class="w"><h1>Aider les loulous</h1><p class="intro">Vos dons règlent les factures des vétérinaires : stérilisations, vaccins, bilans sanguins, radios, opérations. Sans refuge, l’association ne reçoit aucune subvention.</p><div class="actions"><a class="btn" href="{HELLO}" {EXT}>Donner avec HelloAsso</a><a class="btn vide" href="{PAYPAL}" {EXT}>Donner avec PayPal</a></div></div></section>
<section class="bande mimosa"><div class="w"><h2>Ce que votre don permet</h2><p class="intro">Tarifs moyens, selon ce que nous accordent les vétérinaires et les pensions.</p><ul class="tarifs">{''.join(f'<li><b>{m}</b><span>{t}</span></li>' for m,t in T)}</ul></div></section>
<section class="bande nuit"><div class="w deux haut"><div><h2>66 % de votre don reviennent sur vos impôts</h2><p class="intro">L’association est reconnue d’intérêt général et vous remet un reçu fiscal.</p><p>Pour vos impôts 2026, donnez jusqu’au 31 décembre 2026 inclus.</p></div><dl class="entente">{''.join(f'<div><dt>Vous donnez {a}</dt><dd>Il vous en coûte {b}</dd></div>' for a,b in(('25 €','8 €'),('50 €','17 €'),('100 €','34 €')))}</dl></div></section>
<section class="bande"><div class="w"><h2>D’autres façons de donner</h2><ul class="lignes">
<li><h3>Un euro par mois</h3><p>C’est le principe de Teaming : chacun donne 1 € par mois, et chaque euro compte.</p><a class="btn" href="{TEAM}" {EXT}>Rejoindre le Teaming</a></li>
<li><h3>Un virement</h3><p>Nous vous envoyons le RIB de l’association sur simple demande.</p><a class="btn" href="mailto:{MAIL}?subject=Demande%20de%20RIB">Demander le RIB</a></li>
<li><h3>Un chèque</h3><p>À l’ordre de Pour le Bonheur des Loulous, à envoyer c/o Mairie de Drap, 06340 Drap.</p></li>
<li><h3>De la nourriture et du matériel</h3><p>Nourriture, litière, jouets. Vos vieilles couvertures et serviettes nous servent aussi, pour le transport des loulous.</p><a class="btn" href="@actualites">Où les déposer</a></li>
<li><h3>De quoi fabriquer des abris</h3><p>Chutes de linoléum, niches qui ne servent plus : nos bénévoles construisent des cabanes pour les chats libres.</p><a class="btn" href="mailto:{MAIL}?subject=Mat%C3%A9riel%20pour%20les%20abris">Proposer du matériel</a></li>
<li><h3>Un parrainage</h3><p>À partir de 5 € par mois et par filleul, avec des nouvelles régulières.</p><a class="btn" href="@parrainage">Parrainer un loulou</a></li>
<li><h3>Un achat solidaire</h3><p>Porte-clés, bracelets, magnets et plaques vendus au profit de l’association.</p><a class="btn" href="@boutique">Voir la boutique</a></li>
<li><h3>Du temps</h3><p>Collectes, stands, visites avant et après adoption, travail administratif. Nous assurons votre formation.</p><a class="btn" href="@benevole">Devenir bénévole</a></li></ul></div></section>''',[])

P['parrainage']=('Parrainer un chat ou un chien dès 5 € par mois | Loulous','Parrainez Nova, Jack, Lulu ou un autre loulou ou malade pour être adopté, dès 5 € par mois. Reçu fiscal et réduction d’impôt de 66 %.',
f'''<section class="page"><div class="w deux"><div><h1>Parrainer un loulou</h1><p class="intro">Vous ne pouvez pas adopter pour l’instant ? Aidez un animal précis, à partir de 5 € par mois.</p><p>Votre parrainage finance ses soins, son alimentation, parfois un couchage plus confortable, un toilettage, des jouets ou une séance d’ostéopathie.</p><div class="actions"><a class="btn" href="{HELLO}" {EXT}>Parrainer avec HelloAsso</a><a class="btn vide" href="mailto:{MAIL}?subject=Parrainer%20un%20loulou">Choisir mon filleul par e-mail</a></div></div><figure>{img('titi','Titi Roux, chat roux à l’oreille abîmée, couché au calme dans une maison',False)}<figcaption>Titi Roux, enfin à l’abri.</figcaption></figure></div></section>
<section class="bande nuit"><div class="w"><h2>Ils sont avec nous pour toute leur vie</h2><p class="intro">Trop âgés ou trop malades pour être adoptés, ils vivent chez une famille d’accueil. L’association paie leurs soins jusqu’au bout.</p><div class="trois">{''.join(f'<div>{img(k,al,True,'style="object-position:100% 50%"' if k in('whisky','griotte') else '')}<h3>{n}</h3><p>{t}</p></div>' for k,n,al,t in SENIORS)}</div></div></section>
<section class="bande"><div class="w"><h2>Comment ça marche</h2><ol class="etapes"><li><h3>Choisissez</h3><p>L’un de ces animaux ou un loulou à l’adoption. Vous pouvez en parrainer plusieurs.</p></li><li><h3>Donnez chaque mois</h3><p>À partir de 5 €, avec HelloAsso, PayPal ou par virement avant le 10 du mois. Dites-nous pour qui.</p></li><li><h3>Recevez des nouvelles</h3><p>Nous vous prévenons si votre filleul est adopté. Vous arrêtez quand vous le souhaitez, sur simple demande.</p></li></ol></div></section>
<section class="bande mimosa"><div class="w"><h2>10 € par mois vous reviennent à 3,40 €</h2><p class="intro">Le parrainage est considéré comme un don : il ouvre droit à une réduction d’impôt de 66 %. Vous recevez votre reçu fiscal après l’année écoulée.</p></div></section>''',[])

P['benevole']=('Devenir bénévole en protection animale (06) | Loulous','Collectes en magasin, événements, visites d’adoption, administratif : devenez bénévole près de Nice, selon vos disponibilités.',
f'''<section class="ciel page"><div class="w deux"><div><h1>Devenir bénévole</h1><p class="intro">Une fois par semaine, deux fois par mois ou seulement pour un événement : vous donnez le temps que vous avez.</p><div class="actions"><a class="btn" href="mailto:{MAIL}?subject=Devenir%20b%C3%A9n%C3%A9vole">Proposer mon aide</a></div></div><figure>{img('malaya','Malaya, chienne blanche et rousse, tire la langue à côté de la main d’une bénévole',False)}<figcaption>Malaya, adoptée.</figcaption></figure></div></section>
<section class="bande"><div class="w"><h2>Ce que vous pouvez faire</h2><ul class="lignes"><li><h3>Participer aux collectes</h3><p>Dans les supermarchés et magasins de la vallée du Paillon.</p></li><li><h3>Tenir un stand</h3><p>En soutien sur nos événements de l’année.</p></li><li><h3>Rendre visite aux familles</h3><p>Avant et après une adoption, pour s’assurer que tout se passe bien.</p></li><li><h3>Aider à l’administratif</h3><p>Nous assurons votre formation.</p></li></ul></div></section>
<section class="bande nuit"><div class="w"><h2>Venez nous rencontrer</h2><p class="intro">Tous les premiers samedis du mois, de 8 h 30 à 19 h 30, à Intermarché Cantaron. Ou écrivez-nous :</p>{mail()}</div></section>''',[])

P['association']=('Qui sommes-nous ? Association animale à Drap (06) | Loulous','Des bénévoles des Alpes-Maritimes qui sauvent chiens, chats et NAC, stérilisent les chats errants et rapatrient des chiens de l’île Maurice.',
f'''<section class="page"><div class="w deux"><div><h1>Des bénévoles, des familles, pas de cage</h1><p class="intro">Nous sommes une association de protection animale composée de bénévoles, dans les Alpes-Maritimes. Nous venons en aide aux chiens, aux chats et aux NAC : lapins, rongeurs, oiseaux.</p><p>Nous n’avons pas de refuge, ni de box. Nos petits protégés se trouvent en familles d’accueil provisoires : ils restent dans un foyer, entourés et bien traités, et reprennent confiance en l’humain avant de retrouver une famille pour la vie.</p></div>{img('iris','Iris, chienne blanche au masque gris, dans l’herbe avec un collier orange',False)}</div></section>
<section class="bande mimosa"><div class="w"><h2>Ce que nous faisons</h2><ul class="lignes"><li><h3>Sauver</h3><p>Nous sortons des animaux de l’abandon, de la maltraitance et de la rue, lorsque cela est possible.</p></li><li><h3>Nourrir et stériliser les chats errants</h3><p>Nos collectes alimentent 6 nourrisseuses, pour environ 200 chats répartis sur plusieurs îlots de la vallée du Paillon.</p></li><li><h3>Rapatrier des chiens de l’île Maurice</h3><p>Avec un refuge partenaire sur place, des passagers qui les accompagnent en vol et des bénévoles à l’arrivée.</p></li><li><h3>Protéger les lapins et autres NAC</h3><p>18 NAC pris en charge en 2026. Nous sommes membres du Collectif Urgence NAC depuis sa création.</p><a class="btn" href="@actualites">Voir nos combats</a></li><li><h3>Défendre</h3><p>Nous participons régulièrement à des saisies d’animaux maltraités, grandes ou discrètes. À Nice, nous avons aidé des chiens drogués et utilisés pour la mendicité, et les animaux de « l’appartement de l’horreur » de la rue Lamartine. L’association se fait aussi représenter en justice, comme pour Unka.</p></li></ul></div></section>
<section class="bande"><div class="w deux haut"><div><h2>Ils nous soutiennent</h2><p class="intro">Merci aux enseignes qui accueillent nos collectes et aux partenaires de nos sauvetages.</p></div><div class="texte">{''.join(f'<h2>{t}</h2><p>'+', '.join(f'<a href="{u}" {EXT}>{n}</a>' if u else n for n,u in l)+'.</p>' for t,l in PART)}</div></div></section>''',[])

ado=[('malaya','Malaya'),('minette','Minette'),('pilou','Pilou'),('holly','Holly'),('aladin','Aladin'),('pepe','Pépé'),('alona','Alona'),('thais','Thaïs'),('tia','Tia')]
P['adoptes']=('Nos adoptés : les histoires heureuses | Loulous','Zelda, Phoebe, Tsuki et tous les autres : les chiens et chats de Pour le Bonheur des Loulous qui ont trouvé leur famille pour la vie.',
f'''<section class="page"><div class="w"><h1>Ils ont trouvé leur famille</h1><p class="intro">Voici pourquoi nous faisons tout cela.</p></div></section>
<section class="bande mimosa" id="zelda"><div class="w deux"><figure>{img('zelda1','Zelda chiot, assise avec un collier jaune, à son arrivée en France',False)}<figcaption>Zelda à son arrivée.</figcaption></figure><div><h2>Zelda</h2><p class="intro">Abandonnée toute petite sur une plage de l’île Maurice, elle est arrivée en France avec sa sœur Praline.</p><p>Elle boitait. La radio a montré une ancienne fracture du col du fémur : elle souffrait sans se plaindre. Le vétérinaire qui l’a opérée est tombé sous son charme et a demandé à la garder chez lui pour sa convalescence, avec la chienne de la famille. Tout s’est si bien passé qu’elle y est restée.</p></div></div></section>
<section class="bande"><div class="w deux"><div><h2>Phoebe</h2><p class="intro">Trouvée errante en décembre 2023, elle n’a pas été récupérée par sa famille.</p><p>Une famille d’accueil lui a ouvert sa porte, le temps de lui trouver mieux. Phoebe vit maintenant à Monaco, où elle accompagne son humaine partout. Toutes les deux rendent même visite à des malades hospitalisés, pour leur apporter un peu de joie.</p></div>{img('phoebe','Phoebe, chienne rousse, gueule ouverte, assise sur un chemin')}</div></section>
<section class="bande nuit"><div class="w deux haut"><div><h2>Tsuki, alias « P’tit Miracle »</h2><p>Sauvé en décembre 2024, il s’en est sorti grâce à vos dons, aux soins vétérinaires et à Kathy, sa famille d’accueil. Un lien si fort s’est créé qu’elle l’a adopté. Il grandit avec trois chats et un chien, dont Bulma, qui l’a tout de suite traité comme son bébé.</p></div><div><h2>Vanille, en souvenir</h2><p>Vanille a passé ses dix derniers mois chez Gabrielle, qui l’a choyée jusqu’au bout. Merci à elle, et à ses marraines Catherine et Victoria.</p></div></div></section>
<section class="bande"><div class="w"><h2>Et aussi</h2><div class="trois serre">{''.join(f'<div>{img(k,n+", adopté avec l’association")}<h3>{n}</h3></div>' for k,n in ado)}</div><div class="actions"><a class="btn" href="@adopter">Voir ceux qui attendent encore</a></div><p style="margin-top:26px">Vous avez adopté un de nos loulous ? Envoyez-nous de ses nouvelles : <a href="mailto:cecilepbl@gmail.com">cecilepbl@gmail.com</a></p><div></div></div></section>''',[])

P['conseils']=('Accueillir un chien ou un chat adopté : nos conseils | Loulous','La règle des 3 jours, 3 semaines, 3 mois, les promenades du chiot, les dangers de la maison pour un chaton : bien préparer l’arrivée de votre loulou.',
f'''<section class="page"><div class="w"><h1>Bien accueillir votre loulou</h1><p class="intro">Il lui faut du temps. Chaque animal est unique et s’adapte à son rythme.</p></div></section>
<section class="bande ciel"><div class="w"><h2>Un chien : 3 jours, 3 semaines, 3 mois</h2><p class="intro">Un repère courant pour comprendre ses premières réactions.</p><ol class="etapes"><li><h3>3 jours pour souffler</h3><p>Il peut être dépassé, se cacher, avoir peur ou bouder sa gamelle. Laissez-le tranquille et restez calme.</p></li><li><h3>3 semaines pour s’habituer</h3><p>Il comprend votre routine et se détend. Son vrai caractère apparaît, parfois avec quelques difficultés.</p></li><li><h3>3 mois pour se sentir chez lui</h3><p>La confiance est là. Il a ses habitudes et un vrai lien avec vous.</p></li></ol></div></section>
<section class="bande"><div class="w deux haut"><div><h2>Combien de temps promener un chiot</h2><p>Trop marcher trop tôt fatigue ses muscles, ses ligaments et ses os. Cela vaut pour toutes les tailles de chien. Évitez aussi les escaliers, les sauts et les sols glissants.</p><p class="petit">Repères indicatifs diffusés par le centre Mon Chien Mon Ami. Votre vétérinaire les adaptera à votre chien.</p></div>
<dl class="entente">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in(('2 mois','15 min'),('3 mois','20 min'),('4 mois','25 min'),('6 mois','45 min'),('8 mois','3 km maximum'),('1 an et plus','1 h et plus')))}</dl></div></section>
<section class="bande nuit"><div class="w"><h2>Un chaton : les dangers de la maison</h2><p class="intro">Comme un bébé, il n’a pas conscience du danger.</p><ul class="lignes"><li><h3>Lave-linge et sèche-linge</h3><p>Les chats aiment dormir dans le tambour. Vérifiez toujours où il se trouve avant de lancer la machine.</p></li><li><h3>Toilettes</h3><p>Rabattez le couvercle : l’eau attire les petits curieux.</p></li><li><h3>Canapé-lit</h3><p>Regardez dessous et dedans avant de le refermer.</p></li><li><h3>Balcon et terrasse</h3><p>Même les adultes font des chutes. Sécurisez au maximum, et ne le laissez jamais y aller seul.</p></li><li><h3>Extérieur</h3><p>Attendez plusieurs semaines : il doit d’abord découvrir toutes les pièces de la maison.</p></li></ul></div></section>''',[])

P['boutique']=('Boutique solidaire pour les animaux | Loulous','Porte-clés en cuir, bracelets, magnets et plaques pour amoureux des animaux, vendus au profit de l’association Pour le Bonheur des Loulous (06).',
f'''<section class="page"><div class="w"><h1>La boutique solidaire</h1><p class="intro">Des petits cadeaux qui aident les loulous. Commandez par e-mail : <a href="mailto:plbl.boutiquesolidaire@gmail.com">plbl.boutiquesolidaire@gmail.com</a></p><div class="actions" style="margin-bottom:10px"><a class="btn" href="{HBOUT}" {EXT}>Payer ma commande sur HelloAsso</a></div>
<div class="trois quatre"><div>{img('portecles','Porte-clés ronds en cuir de toutes les couleurs, décorés d’une patte',False)}<h3>Porte-clés patte</h3><p><strong>6 €, envoi compris.</strong> Créés par Caroline Laperdrix, qu’on retrouve au marché de Contes le mercredi et le samedi. Plusieurs couleurs.</p></div>
<div>{img('bracelets','Trois bracelets brésiliens à motifs de petits poissons')}<h3>Bracelets brésiliens</h3><p><strong>4 € (poissons) ou 3 € (bonbons)</strong>, envoi en plus au tarif lettre. Faits main. Commande : <a href="mailto:cecilepbl@gmail.com">cecilepbl@gmail.com</a></p></div>
<div>{img('carte','Carte à glisser dans le portefeuille : j’ai un animal seul chez moi',True,'style="object-fit:contain;background:#e3ecf8"')}<h3>Carte « J’ai un animal seul chez moi »</h3><p><strong>1,50 € + 1,50 € d’envoi.</strong> À garder dans son portefeuille, avec les personnes à prévenir en cas d’urgence.</p></div>
<div>{img('magnet','Plaque en métal et magnet pour voiture, modèle chihuahua')}<h3>Magnets et plaques</h3><p><strong>Magnet souple 7 €, plaque en métal 10 €</strong>, envoi compris. Plusieurs races de chiens et de chats.</p></div></div></div></section>''',[])

UP='https://pourlebonheurdesloulous.fr/wp-content/uploads/'
P['actualites']=('Actualités et collectes près de Nice | Loulous','Collecte chaque premier samedi du mois à Intermarché Cantaron, marchés, combats pour les NAC, gazettes : la vie de l’association dans le 06.',
f'''<section class="page"><div class="w"><h1>Actualités</h1></div></section>
<section class="bande mimosa"><div class="w deux haut"><div><h2>Collecte chaque premier samedi du mois</h2><p class="intro">À Intermarché Cantaron, de 8 h 30 à 19 h 30. Nous y sommes depuis 6 ans.</p><div class="actions"><a class="btn" href="{FB}" {EXT}>Vérifier la date sur Facebook</a></div></div><div><p>Venez nous rencontrer et déposer vos dons : croquettes, pâtée, nourriture que vos animaux ne mangent plus, matériel pour chiens, chats et NAC.</p><p>Ces collectes nourrissent notamment les chats libres de la vallée du Paillon : 6 nourrisseuses pour environ 200 chats. D’autres collectes ont lieu chez Maxi Zoo et Auchan La Trinité.</p></div></div></section>
<section class="bande"><div class="w"><h2>En cette fin d’année 2026</h2><ul class="lignes"><li><h3>La tombola est tirée</h3><p>35 cadeaux ont trouvé preneur, et les gagnants ont été avisés par e-mail. Merci aux commerçants, aux professionnels et à tous les participants.</p></li><li><h3>Noël des loulous chez Maxi Zoo</h3><p>Tout le mois de décembre, vous avez déposé des dons au pied du sapin du magasin de La Trinité. L’équipe vient de nous les remettre.</p></li><li><h3>400 € du Spar de l’Escarène</h3><p>La cagnotte du magasin a payé une partie de notre facture vétérinaire, pour la deuxième fois cette année.</p></li><li><h3>Des cabanes pour les chats libres</h3><p>L’association Solidarité Animaux en Détresse 06, de Mandelieu, nous a fabriqué des abris isolés pour l’hiver.</p></li><li><h3>Chocolats solidaires</h3><p>18 % de vos achats sont reversés à l’association, et vous avez 20 % de remise. Code d’accès : AJAGBW.</p><a class="btn" href="https://asso.initiatives.fr/" {EXT}>Commander sur Initiatives</a></li><li><h3>Justice pour Unka</h3><p>Retrouvé attaché, assoiffé et affamé, Unka a été défendu au tribunal par notre avocate, Maître Clara Léger-Roustan. Le tribunal a condamné les responsables.</p><a class="btn" href="https://www.nicematin.com/justice/son-chien-est-retrouve-attache-couvert-d-excrements-assoiffe-et-affame-la-proprietaire-et-son-ex-compagnon-condamnes-par-le-tribunal-976929" {EXT}>Lire sur Nice-Matin</a></li></ul></div></section>
<section class="bande nuit"><div class="w"><h2>Nos combats</h2><p class="intro">Avec le Collectif Urgence NAC, nous demandons que les lapins, rongeurs et oiseaux soient protégés comme les chiens et les chats.</p><ul class="lignes"><li><h3>Stop à la vente des NAC</h3><p>La loi interdit la vente de chiens et de chats en animalerie. Les NAC, eux, y sont toujours vendus.</p><a class="btn" href="https://www.mypetition.org/petition/animaux/collectif-urgence-nac-stop-a-vente/279416" {EXT}>Signer la pétition</a></li><li><h3>Leboncoin sans animaux</h3><p>Pour la suppression de la rubrique « Animaux », où des ventes sont déguisées en dons.</p><a class="btn" href="https://www.mypetition.org/petition/animaux/leboncoin-77-7-ventes-deguisees-dons/287943" {EXT}>Signer la pétition</a></li><li><h3>Un fichier des maltraitants</h3><p>Pour que les refuges et les associations puissent refuser une adoption à une personne déjà condamnée. Nous avons manifesté à Nice en septembre et en novembre 2026.</p></li></ul></div></section>
<section class="bande"><div class="w deux haut"><div><h2>Où nous croiser dans l’année</h2><p class="intro">En 2026, vous nous avez retrouvés sur ces événements.</p><ul><li>Canicross de La Trinité</li><li>Woofest, à Nice</li><li>Rokethon, à Monaco</li><li>Marchés de Noël de Contes et de Berre-les-Alpes</li><li>Salon Parenthèse Bien-Être, à Contes</li><li>Vide-grenier de Drap</li></ul></div><div><h2>Nos gazettes</h2><p class="intro">Conseils, histoires d’adoption et vie de l’association, à télécharger.</p><div class="actions"><a class="btn vide" href="{UP}2024/12/GAZETTE-DECEMBRE-02-2024.pdf" {EXT}>Gazette d’hiver 2024 (PDF)</a><a class="btn vide" href="{UP}2024/06/La-GAZETTE-DES-LOULOUS-05062024.pdf" {EXT}>Gazette d’été 2024 (PDF)</a></div></div></div></section>''',[])

P['contact']=('Contacter l’association à Drap (06) | Pour le Bonheur des Loulous','Une question sur une adoption, un accueil ou un don ? Écrivez à l’association Pour le Bonheur des Loulous, à Drap dans les Alpes-Maritimes.',
f'''<section class="mimosa page"><div class="w"><h1>Écrivez-nous</h1><p class="intro">Nous sommes tous bénévoles : l’e-mail est le meilleur moyen de nous joindre.</p>{mail()}<div class="actions"> <a class="btn" href="{MSG}" {EXT}>Messenger</a><a class="btn vide" href="{FB}" {EXT}>Facebook</a><a class="btn vide" href="{IG}" {EXT}>Instagram</a></div></div></section>
<section class="bande"><div class="w"><h2>Pour aller plus vite</h2><ul class="lignes"><li><h3>Vous voulez adopter</h3><p>Commencez par le questionnaire de l’animal qui vous plaît.</p><a class="btn" href="@adopter">Voir les loulous</a></li><li><h3>Vous voulez accueillir</h3><p>Décrivez votre logement, vos animaux et vos disponibilités.</p><a class="btn" href="@famille-d-accueil">Famille d’accueil</a></li><li><h3>Vous voulez nous voir</h3><p>Chaque premier samedi du mois, de 8 h 30 à 19 h 30, à Intermarché Cantaron.</p><a class="btn" href="@actualites">Nos rendez-vous</a></li><li><h3>Vous devez vous séparer d’un animal</h3><p>Écrivez-nous : nous prenons en charge des abandons de particuliers. La priorité va aux animaux déjà sans famille, venus de la fourrière, de la rue ou de la maltraitance.</p></li></ul></div></section>''',[])

P['mentions-legales']=('Mentions légales | Pour le Bonheur des Loulous','Mentions légales du site de l’association Pour le Bonheur des Loulous, 06340 Drap.',
f'''<section class="page"><div class="w texte"><h1 style="margin-bottom:36px">Mentions légales</h1><h2>Éditeur</h2><p>Association Pour le Bonheur des Loulous<br>898 chemin de l’Ubac, 06340 Drap<br>SIRET : 899 744 501 00028<br>RNA : W062016624<br>{MAIL}</p><h2>Hébergeur</h2><p>OVH SAS, 2 rue Kellermann, BP 80157, 59053 Roubaix Cedex 1</p><h2>Propriété intellectuelle</h2><p>Les textes, images et logos de ce site appartiennent à l’association. Toute reproduction ou adaptation est interdite sans son autorisation écrite préalable.</p><h2>Données personnelles et cookies</h2><p>Ce site ne dépose aucun cookie et ne mesure pas votre navigation. Les questionnaires d’adoption et de parrainage sont hébergés par Google Forms, les dons par HelloAsso, PayPal et Teaming, selon leurs propres règles. L’association utilise vos réponses uniquement pour traiter votre demande et ne les cède à aucun tiers. Vous pouvez demander à les consulter, les corriger ou les supprimer en écrivant à l’adresse ci-dessus.</p><h2>Responsabilité et droit applicable</h2><p>L’association n’est pas responsable du contenu des sites externes vers lesquels ce site renvoie. Le site est soumis au droit français. En cas de litige, les tribunaux de Nice sont compétents, sauf si la loi en dispose autrement.</p></div></section>''',[])
P['404']=('Page introuvable | Pour le Bonheur des Loulous','Cette page n’existe pas ou plus.','''<section class="mimosa page" style="min-height:56vh"><div class="w"><h1>Cette page s’est échappée</h1><p class="intro">Le loulou que vous cherchez a peut-être été adopté. D’autres attendent encore leur famille.</p><div class="actions"><a class="btn" href="@adopter">Voir les loulous à adopter</a></div></div></section>''',[])

MENU=[('adopter','Adopter'),('famille-d-accueil','Famille d’accueil'),('aider','Nous aider'),('actualites','Actualités'),('association','L’association'),('contact','Contact')]
def tete(s):
    cur='adopter' if s.startswith('loulous/') else s
    return f'''<a class="saut" href="#contenu">Aller au contenu</a><header class="tete"><div class="w"><a class="marque" href="@" aria-label="Pour le Bonheur des Loulous, accueil"><img src="IMG/logo.svg" alt="" width="280" height="260"><span>Pour le Bonheur<br>des Loulous</span></a><button class="btn vide burger" type="button" aria-expanded="false" aria-controls="menu">Menu</button><nav class="menu" id="menu" aria-label="Menu principal">{''.join(f'<a href="@{k}"'+(' aria-current="page"' if k==cur else '')+f'>{t}</a>' for k,t in MENU)}<a class="btn" href="{HELLO}" {EXT}>Faire un don</a></nav></div></header>'''
def li(l):return '<ul>'+''.join(f'<li><a href="{h}"{" "+EXT if h.startswith("http") else ""}>{t}</a></li>' for h,t in l)+'</ul>'
PIED=f'''<footer class="pied"><div class="w"><div><div><img src="IMG/logo.svg" alt="Logo Pour le Bonheur des Loulous" width="280" height="260" loading="lazy"><p>Association de protection animale<br>Drap (06340), vallée du Paillon<br>Alpes-Maritimes</p></div><div><h2>Adopter</h2>{li([('@adopter','Loulous à l’adoption'),('@conseils','Conseils d’arrivée'),('@adoptes','Nos adoptés')])}</div><div><h2>Aider</h2>{li([('@aider','Faire un don'),('@parrainage','Parrainer'),('@famille-d-accueil','Famille d’accueil'),('@benevole','Bénévolat'),('@boutique','Boutique solidaire')])}</div><div><h2>L’association</h2>{li([('@association','Qui sommes-nous ?'),('@actualites','Actualités'),('@contact','Contact'),(FB,'Facebook'),(IG,'Instagram')])}</div></div><p class="bas">© 2026 Pour le Bonheur des Loulous. <a href="@mentions-legales">Mentions légales</a></p></div></footer>'''

ORG={"@type":"NGO","@id":BASE+"/#association","name":NOM,"url":BASE+"/","logo":BASE+"/img/logo.svg","image":BASE+"/img/partage.jpg","email":MAIL,"description":"Association de protection animale sans refuge : chiens, chats et NAC accueillis en familles d’accueil et proposés à l’adoption dans les Alpes-Maritimes.","address":{"@type":"PostalAddress","addressLocality":"Drap","postalCode":"06340","addressRegion":"Alpes-Maritimes","addressCountry":"FR"},"areaServed":["Drap","Nice","Vallée du Paillon","Alpes-Maritimes"],"sameAs":[FB,IG]}
def ld(s,t,f):
    g=[ORG,{"@type":"WebPage","@id":f"{BASE}/{s}","url":f"{BASE}/{s}","name":t,"inLanguage":"fr","about":{"@id":BASE+"/#association"}}]
    if s:
        it=[('Accueil',BASE+'/')]
        if s.startswith('loulous/'):it.append(('Adopter',BASE+'/adopter'))
        it.append((t.split(' | ')[0],f'{BASE}/{s}'))
        g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(it)]})
    if f:g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":r}} for q,r in f]})
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)+'</script>'

insec=lambda x:re.sub(r'(\d) h\b',r'\1'+chr(160)+'h',re.sub(r' ([?!:;€»])',chr(160)+r'\1',x)).replace('« ','«'+chr(160))
P={s:(t,d,insec(c),f) for s,(t,d,c,f) in P.items()}

# ---------- Version en ligne
shutil.rmtree('dist',ignore_errors=True);os.makedirs('dist/loulous');shutil.copytree('img','dist/img');shutil.copytree('fonts','dist/fonts')
logo=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 260"><path fill-rule="evenodd" d="{paw["full"]}"/></svg>'
fav='<svg xmlns="http://www.w3.org/2000/svg" viewBox="24 33 232 232"><rect x="24" y="33" width="232" height="232" rx="52" fill="#ffc93a"/><g fill="#16305a" transform="translate(28 30) scale(.8)">'+''.join(f'<path d="{s["d"]}"/>' for s in paw['shapes'])+'</g></svg>'
open('dist/img/logo.svg','w').write(logo);open('dist/favicon.svg','w').write(fav)
FACE='''@font-face{font-family:"Young Serif";src:url(FONT/young-serif.woff2) format("woff2");font-display:swap}
@font-face{font-family:Figtree;font-weight:300 900;src:url(FONT/figtree.woff2) format("woff2");font-display:swap}
'''
open('dist/site.css','w').write(FACE.replace('FONT','fonts')+css);open('dist/site.js','w').write(js)
if os.path.exists('partage.jpg'):shutil.copy('partage.jpg','dist/img/partage.jpg')
for a in A:Image.open(f"img/{a['im'][0]}.webp").save(f"dist/img/partage-{a['s']}.jpg",quality=88)
for s,(t,d,c,f) in P.items():
    up='../' if '/' in s else '';ab=RACINE if s=='404' else up
    og=f"partage-{s.split('/')[1]}.jpg" if '/' in s else 'partage.jpg'
    h=f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{E(d)}">
{'<meta name="robots" content="noindex">' if DEMO or s=='404' else ''}
{'' if s=='404' else f'<link rel="canonical" href="{BASE}/{s}">'}
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="{NOM}">
<meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(d)}"><meta property="og:url" content="{BASE}/{s}"><meta property="og:image" content="{BASE}/img/{og}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(t)}"><meta name="twitter:description" content="{E(d)}"><meta name="twitter:image" content="{BASE}/img/{og}">
<meta name="theme-color" content="#ffc93a">
<link rel="icon" href="{ab}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{ab}fonts/young-serif.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{ab}fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ab}site.css">
{ld(s,t,f) if s!='404' else ''}
</head>
<body>
{tete(s)}
<main id="contenu">
{c}
</main>
{PIED}
<script src="{ab}site.js" defer></script>
</body>
</html>
'''
    h=h.replace('IMG/',ab+'img/').replace('href="@"',f'href="{ab or "./"}"');h=re.sub(r'href="@([^"]+)"',lambda m:f'href="{ab}{m[1]}"',h)
    open(f"dist/{s or 'index'}.html",'w').write(h)
idx=[s for s in P if s not in('404',)]
open('dist/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{BASE}/{s}</loc><lastmod>{JOUR}</lastmod></url>\n' for s in idx)+'</urlset>\n')
open('dist/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
lt=f'''# {NOM}

> Association de protection animale de bénévoles, basée à Drap (06340), vallée du Paillon, Alpes-Maritimes. Sans refuge ni box : chiens, chats et NAC vivent en famille d’accueil jusqu’à leur adoption.

- E-mail : {MAIL}
- Facebook : {FB}
- Instagram : {IG}
- Collecte : chaque premier samedi du mois, de 8 h 30 à 19 h 30, à Intermarché Cantaron

## Animaux à l’adoption (au 27 décembre 2026)
'''+''.join(f"- [{a['n']}]({BASE}/loulous/{a['s']}) : {', '.join(x for x in(genre(a).lower(),a['age'],a['kg']) if x)}. {a['c']}. Entente chiens : {OUI[a['chien']].lower()} ; chats : {OUI[a['chat']].lower()}.\n" for a in A)+'\n## Pages\n'+''.join(f"- [{P[s][0].split(' | ')[0]}]({BASE}/{s}) : {P[s][1]}\n" for s in idx if '/' not in s)+'\n## Questions fréquentes\n'+''.join(f'### {q}\n{r}\n\n' for q,r in FAQ)
open('dist/llms.txt','w').write(lt)

# ---------- Aperçu : un seul fichier, pages affichées selon l'adresse après #
b64=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
im={n[:-5]:b64('img/'+n,'image/webp') for n in sorted(os.listdir('img')) if n.endswith('.webp')}
im['logo']='data:image/svg+xml;base64,'+base64.b64encode(logo.encode()).decode()
nom=lambda s:(s.split('/')[-1] or 'accueil')
corps=''.join(f'<div data-vue="{nom(s)}" data-titre="{E(t)}"{" hidden" if s else ""}>{c}</div>' for s,(t,d,c,f) in P.items() if s!='404')
h=tete('')+f'<main id="contenu">{corps}</main>'+PIED
h=h.replace('href="@"','href="#accueil"');h=re.sub(r'href="@([^"]+)"',lambda m:f'href="#{nom(m[1])}"',h)
h=re.sub(r'<img src="IMG/([\w-]+)\.\w+"',r'<img data-i="\1"',h);h=re.sub(r'<image href="IMG/([\w-]+)\.\w+"',r'<image data-i="\1"',h)
face=FACE
for f in('young-serif','figtree'):face=face.replace(f'FONT/{f}.woff2',b64(f'fonts/{f}.woff2','font/woff2'))
vue='''<script>{const I=%s;document.querySelectorAll('[data-i]').forEach(e=>e.setAttribute(e.tagName==='IMG'?'src':'href',I[e.dataset.i]));
const V=[...document.querySelectorAll('[data-vue]')];const va=()=>{const k=location.hash.slice(1)||'accueil';if(k==='contenu')return;const v=V.find(x=>x.dataset.vue===k)||V[0];V.forEach(x=>x.hidden=x!==v);document.title=v.dataset.titre;document.querySelectorAll('.menu a').forEach(a=>{const h=a.getAttribute('href');a.toggleAttribute('aria-current',h==='#'+v.dataset.vue||(h==='#adopter'&&!!v.querySelector('.fiche')))});scrollTo({top:0,behavior:'instant'})};addEventListener('hashchange',va);va()}</script>'''%json.dumps(im)
open('apercu-site-loulous.html','w').write(f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>{NOM}</title><meta name="viewport" content="width=device-width, initial-scale=1"><style>{face}{css}</style></head><body>{h}{vue}<script>{js}</script></body></html>')
for s,(t,d,_,_2) in P.items():
    if len(t)>66 or len(d)>165 or len(d)<60:print('longueur',s,len(t),len(d))
print(len(P),'pages, aperçu',os.path.getsize('apercu-site-loulous.html')//1024,'Ko')
