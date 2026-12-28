FC='https://docs.google.com/forms/d/e/1FAIpQLScX7mNTPd15PqVfwvwqgBi2c3ZsVXygB54Z6ZbHJWBbVYl7fw/viewform'
FT='https://docs.google.com/forms/d/e/1FAIpQLSfHOxW2Z-gDJkhF6Bv-jnD0WN3MLWRW9UGKQd64lat72ZAzjw/viewform'
MSG='https://m.me/61579453816577'
MAIL='pourlebonheurdesloulous@gmail.com'
FB='https://www.facebook.com/profile.php?id=61579453816577'
IG='https://www.instagram.com/pourlebonheurdesloulous/'
HELLO='https://www.helloasso.com/associations/pour-le-bonheur-des-loulous/formulaires/1'
HBOUT='https://www.helloasso.com/associations/pour-le-bonheur-des-loulous/formulaires/4'
PAYPAL='https://www.paypal.com/paypalme/pourlebonheurdeslou?locale.x=fr_FR'
TEAM='https://www.teaming.net/lous?lang=fr_FR'
CERT='Certificats d’engagement et de santé fournis.'
CHAT=['Fenêtres, balcon et terrasse sécurisés en appartement','Loin des routes passantes en maison']
# chien / chat / enfants : oui, non, ? (non précisé par l'association)
A=[
dict(s='falko',n='Falko',e='chien',g='m',age='7 ans et demi',kg='30 kg',maj='du 16 décembre 2026',c='Très affectueux, joueur et proche de l’humain',chien='oui',chat='non',enf='?',
 t=['Falko est un chien très affectueux, joueur et proche de l’humain. Il a une bonne base d’éducation, sait rester seul et n’est pas destructeur.',
    'Il est aussi très dynamique et a besoin d’être canalisé. Des cours d’éducation sont en place pour la gestion des émotions et de la frustration, et l’association fournira un suivi éducatif.','Falko a perdu sa première maîtresse. Le père de celle-ci l’avait gardé avec lui, jusqu’à ce que sa propre santé ne le permette plus. Il l’a confié à l’association pour son bien.'],
 v=['Des adoptants sportifs, qui apprécient l’interaction avec un chien'],sante=['Identifié','Vacciné','Déparasité (interne et externe)','Castré','Bilan sanguin OK','Test leishmaniose négatif'],f='Frais d’adoption réduits.',im=['falko']),
dict(s='cayenne',n='Cayenne',e='chien',g='f',age='11 ans',kg='24 kg',maj='du 20 décembre 2026',c='Très gentille, dynamique et affectueuse',chien='oui',chat='?',enf='?',
 t=['Cayenne nous a été confiée après la recomposition d’une famille. Elle était de trop : on la laissait à part, enfermée seule dans une pièce toute la journée.',
    'C’est une très gentille chienne, dynamique et affectueuse. Elle vivait à la campagne et tire beaucoup en laisse. Elle mérite un foyer qui s’occupera bien d’elle pour le reste de sa vie.'],
 v=['Un foyer présent, qui prendra soin d’elle pour le reste de sa vie'],sante=['Identifiée','Vaccinée','Déparasitée (interne et externe)','Stérilisée','Bilan sanguin OK','Test leishmaniose négatif'],f='Pas de frais d’adoption : don libre.',im=['cayenne']),
dict(s='betsy',n='Betsy',e='chien',g='f',age='11 mois',kg='17 kg',maj='du 24 novembre 2026',c='Jeune, dynamique, affectueuse une fois en confiance',chien='oui',chat='oui',enf='?',
 t=['Betsy est une jeune chienne dynamique, et affectueuse une fois en confiance.','Elle adore être dehors et jouer avec ses congénères : il lui faut un extérieur et un copain.'],
 v=['Un extérieur bien clôturé','Un autre chien joueur à la maison'],sante=['Identifiée','Vaccinée (rage comprise)','Déparasitée (interne et externe)','Stérilisée'],f='Frais d’adoption à prévoir.',im=['betsy','betsy-2']),
dict(s='perle',n='Perle',e='chien',g='f',age='7 ans',kg='29 kg',maj='de fin octobre 2026',c='Braque de Weimar, intelligente et très dynamique',chien='oui',chat='non',enf='non',
 t=['Perle est un braque de Weimar. Son humain est décédé, et on nous a demandé de l’aide pour elle.','C’est une chienne très dynamique, éduquée et intelligente, affectueuse une fois en confiance. Elle est aussi anxieuse et très protectrice : elle a déjà pincé, et elle a été évaluée. Un accompagnement éducatif est possible avec sa future famille.'],
 v=['Une famille sportive, qui a déjà l’expérience des chiens','Pas d’enfants, pas de chats','Un jardin bien clôturé, obligatoire'],sante=['Identifiée','Vaccinée (leishmaniose comprise)','Déparasitée (interne et externe)','Stérilisée'],f='Frais d’adoption à prévoir.',im=['perle','perle-2']),
dict(s='willy',n='Willy',e='chat',g='m',age='3 ans',kg='',maj='de décembre 2026',c='Petit rouquin très bavard, en quête de caresses',chien='?',chat='?',enf='non',
 t=['Willy est un adorable chat qui recherche la compagnie et les caresses. Notre petit rouquin est très bavard.','Il a été abandonné dans la rue, à Drap, et il a besoin d’être rassuré.'],
 v=['Une famille présente et calme, qui aime l’interaction avec son chat','Pas de jeunes enfants']+CHAT,sante=['Identifié','Vacciné','Déparasité (interne et externe)','Castré','Tests FIV et FeLV négatifs'],f='Frais d’adoption à prévoir.',im=['willy','willy-2']),
dict(s='birdy-bianca',n='Birdy et Bianca',e='chat',g='p',age='4 mois',kg='',maj='de décembre 2026',c='Deux sœurs à adopter ensemble',chien='?',chat='?',enf='?',
 t=['Birdy et Bianca sont sœurs, et à adopter ensemble.','Ce sont deux petites puces adorables : sociables, curieuses, affectueuses et joueuses. Birdy est un peu plus calme.'],
 v=['Une adoption en duo']+CHAT,sante=['Identifiées','Vaccinées','Déparasitées (interne et externe)','Stérilisation obligatoire à 6 mois'],f='Frais d’adoption à prévoir.',im=['birdy-bianca','birdy-bianca-2']),
dict(s='balou',n='Balou',e='chat',g='m',age='5 ans',kg='',maj='du 28 novembre 2026',c='Adore la compagnie, les caresses et le jeu',chien='?',chat='oui',enf='?',
 t=['Balou est un adorable chat qui adore la compagnie et les caresses. Il est aussi très joueur.','Il aura besoin d’une famille présente, car il n’aime pas rester seul.'],
 v=['Une famille présente']+CHAT,sante=['Identifié','Vacciné','Déparasité (interne et externe)','Castré','Tests FIV et FeLV négatifs'],f='Frais d’adoption à prévoir.',im=['balou','balou-large']),
dict(s='xena',n='Xena',e='chat',g='f',age='2 ans',kg='',maj='du 10 novembre 2026',c='Joueuse, affectueuse et exclusive',chien='non',chat='non',enf='non',
 t=['Xena est une minette joueuse et affectueuse.','Elle est exclusive : elle devra être le seul animal du foyer.'],
 v=['Aucun autre animal à la maison','Pas de jeunes enfants']+CHAT,sante=['Identifiée','Vaccinée','Déparasitée (interne et externe)','Stérilisée'],f='Frais d’adoption à prévoir.',im=['xena']),
dict(s='tigrou',n='Tigrou',e='chat',g='m',age='10 ans',kg='',maj='du 3 novembre 2026',c='Exclusif, bavard, joueur et affectueux',chien='?',chat='non',enf='non',
 t=['Tigrou est un chat exclusif, bavard, joueur et affectueux.','Il a quand même son petit caractère, et sait se faire comprendre quand il ne veut plus d’interaction.'],
 v=['Pas d’autre chat','Pas de jeunes enfants','Un petit extérieur sécurisé serait le bienvenu']+CHAT,sante=['Identifié','Vacciné','Déparasité (interne et externe)','Castré','Tests FIV et FeLV négatifs','Bilan sanguin OK'],f='Don libre, 50 € minimum.',im=['tigrou']),
dict(s='vanilla-cookie',n='Vanilla et Cookie',e='lapin',g='p',age='1 an et demi',kg='',maj='de novembre 2026',c='Inséparables, à adopter ensemble',chien='?',chat='?',enf='?',
 t=['Deux lapins nains tête de lion, inséparables, à adopter ensemble.','Abandonnés tout bébés dans la nature, déjà repérés par des rats et des chats, ils ont été sauvés à temps. Ils rêvent maintenant d’un foyer où se sentir en sécurité et choyés.'],
 v=['De l’espace pour courir : un extérieur ou une grande zone de vie','Pas de cage : un lapin a besoin de liberté pour être heureux'],sante=['Vaccinés','Vermifugés','Stérilisés'],f='Frais d’adoption à prévoir.',im=['vanilla-cookie']),
dict(s='chablan',vieux=1,n='Chablan',e='chat',g='m',age='11 ans',kg='',maj='du 14 juin 2026',c='Très gentil et affectueux',chien='oui',chat='oui',enf='non',
 t=['Chablan est un très gentil chat, affectueux. Il est porteur du FIV.','Il peut être adopté avec son frère, qui n’a pas le FIV et qui est très affectueux lui aussi.'],
 v=['Une famille calme et patiente, des personnes retraitées par exemple','Pas de jeunes enfants']+CHAT,sante=['Identifié','Déparasité (interne et externe)','Castré','FIV positif, FeLV négatif','Bilan sanguin OK'],f='Don libre, 50 € minimum.',im=['chablan','chablan-2']),
dict(s='filou',vieux=1,n='Filou',e='chat',g='m',age='11 ans',kg='',maj='du 8 juin 2026',c='Très gentil, avec une oreille qui fait son charme',chien='oui',chat='oui',enf='non',
 t=['Filou est un très gentil chat, qui a besoin de temps pour accorder sa confiance. Son oreille abîmée fait son charme.','Il peut être adopté avec son frère, qui est très affectueux.'],
 v=['Une famille calme et patiente, des personnes retraitées par exemple','Pas de jeunes enfants']+CHAT,sante=['Identifié','Vacciné','Déparasité (interne et externe)','Castré','Tests FIV et FeLV négatifs','Bilan sanguin OK'],f='Don libre, 50 € minimum.',im=['filou']),
dict(s='joyeux',vieux=1,n='Joyeux',e='chat',g='m',age='11 ans',kg='',maj='du 4 juin 2026',c='N’a jamais assez de câlins',chien='oui',chat='oui',enf='non',
 t=['Joyeux est un chat vraiment très gentil et très affectueux. Il n’a jamais assez de câlins !','Il peut être adopté avec son frère, tout aussi gentil mais plus craintif.'],
 v=['Une famille calme et présente, des personnes retraitées par exemple','Pas de jeunes enfants']+CHAT,sante=['Identifié','Vacciné','Déparasité (interne et externe)','Castré','Tests FIV et FeLV négatifs','Bilan sanguin OK'],f='Don libre, 50 € minimum.',im=['joyeux']),
]
# Gardés par leur famille d'accueil (à confirmer) : fiches retirées du site le 28/12/2026. Vider cette liste pour les remettre.
RETIRES={'joyeux','filou','chablan'}
A=[a for a in A if a['s'] not in RETIRES]
FAQ=[
('Où se trouve l’association Pour le Bonheur des Loulous ?','L’association est basée à Drap (06340), dans la vallée du Paillon, près de Nice. Ses animaux sont proposés à l’adoption dans les Alpes-Maritimes.'),
('Peut-on visiter un refuge ?','Non : l’association n’a ni refuge ni box. Tous les animaux vivent en famille d’accueil jusqu’à leur adoption.'),
('Comment adopter un chien ou un chat ?','Choisissez un loulou, puis remplissez le questionnaire d’adoption indiqué sur sa fiche. Si votre foyer lui correspond, l’association vous contacte pour organiser une rencontre.'),
('Combien coûte une adoption ?','Le montant dépend de l’animal et figure sur sa fiche : frais d’adoption, frais réduits ou don libre. Pour certains animaux âgés, c’est un don libre.'),
('Les animaux sont-ils vaccinés et stérilisés ?','Chaque fiche détaille la situation de l’animal : identification, vaccins, déparasitage, stérilisation, tests et bilan sanguin. Un certificat de santé et un certificat d’engagement sont fournis.'),
('Combien coûte le rôle de famille d’accueil ?','L’association fournit la nourriture, la litière et le matériel, et prend en charge les frais vétérinaires jusqu’à l’adoption.'),
('Comment faire un don à l’association ?','En ligne avec HelloAsso ou PayPal, avec 1 € par mois sur Teaming, par virement (RIB sur demande) ou par chèque à l’ordre de Pour le Bonheur des Loulous, c/o Mairie de Drap, 06340 Drap.'),
('Mon don est-il déductible des impôts ?','Oui. L’association est reconnue d’intérêt général et vous remet un reçu fiscal : votre don ouvre droit à une réduction d’impôt de 66 %. Un don de 50 € vous revient à 17 €.'),
('Je dois me séparer de mon animal, pouvez-vous m’aider ?','Oui, elle prend en charge des abandons de particuliers. La priorité va aux animaux déjà sans famille, venus de la fourrière ou de la rue, ou victimes de maltraitance.'),
]
