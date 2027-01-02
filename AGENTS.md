# VivreAnyons publishing rules

## Latest article on the homepage

When publishing a new editorial article, include accurate `Article` JSON-LD with
`headline`, `description`, `datePublished`, `dateModified`, and `image`.
Keep `datePublished` unchanged when editing an existing article. Do not assign
today's publication date to an imported old article merely because it was updated.
Give the article image a descriptive alt attribute and preserve its dimensions.

Append each new article to the root sitemap (entries added later resolve articles
published on the same day), and update its category and all-pages index.
Before publishing, run `python tools/update_latest_article.py` from the repository
root. Commit its changes to all three homepages together with the article. This
selects the latest `datePublished`, not `dateModified`, and creates the homepage
card with a clickable title, summary, date and photograph. The card stays in the
HTML so that it also works without JavaScript and is visible to search engines.

Keep the existing site navigation, banners, cookie controls and footer intact.
Verify the featured title links to the new article and the photo loads after
deployment. Do not substitute an old article just because its content was edited.


## Préférence éditoriale enregistrée le 4 octobre 2026

Pour les articles de Vivre à Nyons, conserver les avis utiles et les intégrer naturellement au texte, sans les noms de leurs auteurs et sans indiquer leur provenance (Google, commentaires, plateforme ou personne). Reformuler fidèlement les appréciations et les réserves ; ne pas inventer de témoignage ni de visite personnelle. Les liens vers les sources officielles restent possibles pour les coordonnées, horaires, tarifs et autres renseignements pratiques.


## Écriture des avis — consigne enregistrée le 4 octobre 2026

- Garder une voix simple, chaleureuse et concrète, à la manière de Papy Chris : phrases de longueurs variées, mots courants, situations du quotidien, sans ton publicitaire ni tournures automatiques répétées.
- Reprendre le plus possible les appréciations utiles fournies : sérieux, qualité du travail, efficacité, accueil, écoute, conseils, confiance et difficultés de disponibilité. Conserver aussi les réserves, sans les amplifier.
- Intégrer ces appréciations dans le récit, sans annoncer qu’elles viennent d’avis, de commentaires, de témoignages ou d’une plateforme ; ne pas afficher les noms de leurs auteurs. Les noms publics des artisans et entreprises peuvent rester pour identifier qui contacter.
- Reformuler sans recopier de longs passages, sans inventer une visite, un client, un chantier, une note, un consensus ou une promesse de résultat. Une recommandation brève reste une appréciation brève.
- Exemple de ton : « Le travail de Faure est apprécié pour son sérieux. Morin plaît pour son efficacité et son contact sympathique. Reste à demander un vrai créneau : un artisan peut être bon et avoir son planning rempli. »

## Écriture concrète — complément enregistré le 5 octobre 2026

Pour reformuler les appréciations fournies, observer les mots simples, les détails du quotidien et le rythme des phrases. Donner la priorité aux éléments précis qui rendent un lieu agréable ou moins pratique : table et bancs, propreté, ombre, accueil, explications, accès et disponibilité. Varier les longueurs de phrases sans fabriquer de fautes ni de tournures familières systématiques. Ne pas transformer une attention occasionnelle en prestation garantie, ni un cas isolé en règle générale. Aucun style ne garantit un résultat SEO ou l’indétectabilité d’un texte assisté.


## Maillage interne — préférence du 5 octobre 2026

Pour chaque nouvel article, choisir des liens internes directement utiles au sujet et varier les destinations. Ne mettre qu’une seule occurrence de chaque destination dans le corps de l’article. Éviter de renvoyer systématiquement aux arcades ou au marché de Nyons lorsqu’ils n’apportent rien au sujet. Cette règle concerne le texte éditorial, pas la navigation commune du site.

## Lien du marché de Nyons — préférence du 6 octobre 2026

Pour un lien intitulé « Marché de Nyons », utiliser la fiche `/que-faire-nyons/Marche-de-Nyons/` (https://www.vivreanyons.fr/que-faire-nyons/Marche-de-Nyons/). Adapter uniquement le préfixe aux versions de test. Conserver les liens vers les autres articles lorsqu’ils concernent un sujet distinct.

## Nom de la Brasserie de la Place — correction du 6 octobre 2026

Dans la fiche de la Brasserie de la Place à Nyons, ne pas présenter « Café de la Bourse » comme un autre nom de cet établissement. Le nom demandé par le propriétaire du site est « Brasserie de la Place ».


## Questions et réponses — préférence du 7 octobre 2026

Conserver un bloc « Questions / réponses » dans les fiches et nouveaux articles, avec des réponses pratiques correspondant aux informations vérifiées. Les questions adressées aux lecteurs peuvent rester en plus ; elles ne remplacent pas ce bloc. Ne pas supprimer les questions et réponses lors d’une mise à jour.

Ajouter en fin de fiche une section « Sources et liens utiles ». Conserver les liens de discussion locale expressément fournis par l’utilisateur, en distinguant ces échanges des sources officielles pour les renseignements pratiques. Les noms des auteurs des commentaires n’ont pas à apparaître dans le texte de l’article.


## Règle de variation des liens internes — 8 octobre 2026

- Varier les textes cliquables d’une fiche à l’autre selon leur contexte. Ne pas reprendre systématiquement le nom seul d’une destination ou la même formulation.
- Employer des ancres naturelles et descriptives intégrées à la phrase : par exemple « visiter le marché de Nyons », « flâner entre les étals du jeudi » ou « préparer une sortie au marché avec les enfants », selon le sujet de la fiche.
- Cette règle vaut pour tous les liens du texte éditorial : patrimoine, balades, marchés, activités, météo et services. Elle ne demande pas de renommer les menus communs.
- Choisir des destinations réellement utiles au sujet, varier les destinations lorsque cela apporte une information pertinente et conserver une seule occurrence par destination dans le corps de l’article. Ne pas ajouter un lien artificiel uniquement pour varier.
- Conserver les URL canoniques : toutes les formulations concernant le marché de Nyons renvoient à /que-faire-nyons/Marche-de-Nyons/ (avec le préfixe adapté aux versions de test).


## URL des pages — règle du 12 octobre 2026

Utiliser systématiquement les URL canoniques avec un slash final `/` pour tous les liens vers les pages de www.vivreanyons.fr, agenda.vivreanyons.fr et drome.vivreanyons.fr, dans le texte comme dans les menus et les nouvelles fiches. Conserver les paramètres et les ancres. Ne pas ajouter de slash après les noms de fichiers (images, PDF, CSS, JavaScript, calendriers, etc.). Conserver les redirections permanentes 301 des anciennes adresses sans slash vers les adresses avec slash, pour que les liens déjà présents sur le Web restent valides. Ne pas renommer les pages ni changer leur chemin.

## Consigne permanente — publication rapide des articles fournis — 17 octobre 2026

Cette consigne s’applique aux articles transmis par l’utilisateur et déjà préparés dans ChatGPT (recherches historiques, rédaction en trois passes, témoignages, SEO et liens proposés). Pour ce mode de publication, elle prévaut sur les anciennes règles de ce fichier lorsqu’elles demandent de réécrire le texte ou de modifier d’autres pages. La mission est de publier fidèlement, sans recommencer la recherche, avec le minimum de crédits Work et d’opérations inutiles.

### Ce qu’il ne faut pas faire

- Ne pas refaire toutes les recherches historiques déjà effectuées.
- Ne pas relancer une recherche Internet pour chaque paragraphe.
- Ne pas réécrire l’article dans un autre style.
- Ne pas résumer le texte et ne supprimer aucun détail intéressant.
- Ne pas rechercher de nouveaux témoignages.
- Ne pas refaire l’optimisation SEO déjà préparée.
- Ne pas lancer d’audit général du site.

### Ce qu’il faut faire

1. Vérifier uniquement les cinq liens internes proposés et corriger ceux qui n’existent pas.
2. Signaler toute erreur factuelle majeure ou affirmation manifestement douteuse, sans enquêter de nouveau sur tout l’article.
3. Vérifier que la photographie est utilisable et correctement intégrée.
4. Publier l’article complet dans la bonne rubrique, avec sa méta-description, son titre et son permalien.
5. Intégrer les cinq témoignages fournis dans un seul encadré « Ce que vous racontez », en HTML indexable.
6. Vérifier rapidement l’affichage sur ordinateur et mobile.
7. Contrôler que l’URL publiée fonctionne.

### Règles impératives

- Conserver absolument tous les détails historiques, les noms, les dates, les anecdotes et les souvenirs.
- Ne jamais modifier les autres pages, les redirections, les workflows GitHub ou le SEO global.
- Si une information importante semble erronée, la signaler avant de modifier le fond de l’article.
- Ne pas inventer un témoignage, un fait ou une autorisation d’utilisation de photo manquants.
- À la fin, fournir simplement l’URL publiée, les éventuelles corrections indispensables et la confirmation du déploiement. Ne confirmer la publication qu’après vérification effective.

Objectif : publication rapide, propre et fidèle au texte fourni, avec le minimum de crédits et d’opérations inutiles.

## Sources cliquables — rappel permanent du 17 octobre 2026

Dans chaque article publié, les sources documentaires citées doivent être de vrais liens HTML cliquables vers leurs pages précises, et non de simples noms de sites en texte brut. Reprendre les URL fournies ; lorsqu’elles manquent, retrouver et vérifier uniquement les destinations des sources déjà citées, sans recommencer les recherches de fond de l’article. Ne pas inventer d’URL. Une photographie ou un témoignage transmis sans adresse publique reste identifié comme document fourni ; ne pas fabriquer de lien ni d’attribution.

## Accueil — nouveaux articles exclusivement consacrés à Nyons — 17 octobre 2026

Règle permanente demandée par le propriétaire : dans le bloc des nouveaux / derniers articles de la page d’accueil, ne jamais afficher d’article consacré à une autre ville que Nyons. Cette règle s’applique aussi aux actualisations automatiques et aux sélections éditoriales manuelles, quelle que soit la date de publication.

Les articles d’Avignon, Lyon, Marseille ou de toute autre commune restent dans leurs rubriques, sans entrer dans ce bloc de l’accueil. Une mention de Nyons dans le texte, une proximité géographique ou la signature « Vivre à Nyons » ne rendent pas un article extérieur admissible. Conserver uniquement les articles dont le sujet est Nyons ; laisser de côté les sujets ambigus jusqu’à leur vérification.

Ne pas modifier les autres sections de l’accueil pour appliquer cette règle. La sélection est filtrée dans `tools/update_latest_article.py` ; ne jamais réintroduire une sélection globale par simple date. Vérifier ce critère avant toute publication ou actualisation du bloc.


## Mémoire de France — classement par ville — 18 octobre 2026

Cette règle concerne la préparation et la publication des récits historiques de Mémoire de France. Elle complète les règles de publication fidèle : ne pas refaire les recherches ni réécrire un article déjà préparé.

- Conserver chaque ancien article à son URL exacte, avec son canonical. Ne pas déplacer, recopier intégralement ou rediriger les anciens récits, y compris Histoire-Geo et les anciennes versions de test.
- Avant de créer une ville, consulter tools/memory-cities.json et les dossiers exacts. Réutiliser les index existants, notamment Lille, Marseille et Malo-les-Bains ; respecter la casse des régions, départements et villes.
- Créer un nouveau récit directement sous Région/Département/Ville/slug/index.html. Pour Avignon : Provence-Alpes-Cote-dAzur/Vaucluse/Avignon/slug/index.html. Fournir le canonical final exact et la vraie date de publication dans le HTML préparé.
- Utiliser tools/update_memory_cities.py --add-article ID_VILLE SLUG HTML_PREPARE, d’abord avec --plan-only, pour préparer simultanément le récit, sa carte, les index parents et le sitemap. Le HTML préparé reste hors du répertoire publié. Une nouvelle ville se définit avec --city-definition et son premier récit ; ne jamais créer de page vide.
- Après la préparation, exécuter tools/update_memory_cities.py --check et les contrôles de liens / navigateur prévus par .github/workflows/memory-cities-check.yml. Deux générations doivent être stables. Consulter tools/MEMORY-CITIES.md pour le détail.
- Une publication strictement limitée à Mémoire de France utilise le marqueur de commit Memory-Cities-Only: true, afin d’éviter les réécritures automatiques de l’accueil, de l’immobilier et du SEO global. Ne pas utiliser ce marqueur pour masquer des changements d’autres rubriques et ne pas lancer ces générateurs globaux pour une simple mise à jour des index de ville.
- Publier seulement après les vérifications et l’autorisation applicable. Contrôler ensuite les URL exactes et les photographies. La PR de nettoyage n° 1 reste séparée et ne doit pas être fusionnée à cette occasion.

## Publication directe des articles fournis — 18 octobre 2026

Consigne explicite du propriétaire : « ben oui publie toujours ». Les articles complets qu’il transmet pour Vivre à Nyons sont à publier directement après les vérifications habituelles et confirmation des droits de la photographie, sans redemander un accord de publication pour chaque article. Cette autorisation remplace les mentions génériques d’attente d’accord figurant dans les anciens documents de préparation. Une nouvelle demande explicite de brouillon, d’attente ou de non-publication prévaut sur cette règle. Conserver les anciennes URL et le texte fourni ; confirmer seulement après vérification du déploiement et de la page publique.


## Témoignages — consigne permanente du 22 octobre 2026

Ne jamais afficher la mention « Commentaires Facebook » dans les fiches, y compris les titres, textes, légendes, sources, attributs d’accessibilité et réponses de FAQ. Présenter ces passages comme des souvenirs ou des témoignages, sous « Ce que vous racontez ❤️ », sans annoncer leur provenance Facebook. Conserver intégralement le contenu authentique, les personnes citées et les liens existants. Pour les nouvelles fiches Mémoire de France, reprendre le cadre de l’article « Tour Eiffel en 1946 » : un seul encadré, un titre par témoignage et une présentation lisible sur mobile.

## Modèle de mise en page Mémoire de France — 27 octobre 2026

Le propriétaire demande d’enregistrer comme modèle permanent l’article de Bray-Dunes : https://www.vivreanyons.fr/Hauts-de-France/Nord/Bray-Dunes/bray-dunes-1960-cafes-souvenirs/ .

Pour les nouveaux récits Mémoire de France et les corrections de mise en page demandées, utiliser ce modèle : photographie principale en tête à l’intérieur de l’article, avant l’introduction ; autres photographies intégrées aux passages correspondants ; texte dans une grande colonne et navigation à droite sur ordinateur ; une seule colonne sur mobile, avec navigation après le récit. Ne pas placer la photographie principale dans une colonne séparée à gauche. Conserver les images originales sans retouche ni recadrage dans l’article, leurs proportions, légendes et possibilité d’agrandissement. Garder les repères historiques après l’introduction, un seul encadré « Ce que vous racontez ❤️ » et les questions / réponses dans l’article. Le style réutilisable est /assets/memory-article.css avec la classe memory-article-page sur body.

Les index de villes gardent leurs cartes regroupées dans une seule grille, avant la navigation de fin de page. Ne pas changer les URL, le texte, les témoignages ou les métadonnées à l’occasion d’une simple correction de mise en page.

### Référence visuelle précisée par le propriétaire — 27 octobre 2026

La référence la plus récente pour le positionnement est https://www.vivreanyons.fr/Hauts-de-France/Nord/Lille/temple-disparu-wazemmes/ . Reprendre ses deux colonnes (grand récit à gauche, navigation à droite), ses photographies centrées dans le récit et non dans une colonne séparée, ainsi que son affichage mobile. Le sommaire automatique dans le corps est masqué comme dans ce modèle. Utiliser des sélecteurs suffisamment précis pour que les règles générales de .feature-layout.has-sidebar et la navigation historique ne replacent pas le récit au centre de trois colonnes. Vérifier les colonnes calculées et l’affichage réel après chargement des scripts du site avant de confirmer une correction. Le style partagé reste /assets/memory-article.css, version 20261027-wazemmes.

## Publication rapide des textes fournis — 30 octobre 2026

Consigne explicite du propriétaire : « Publie ce texte tel quel avec mes photos autorisées, sans nouvelle recherche ni réécriture. Fais seulement les contrôles indispensables et ajoute-le à l’accueil. »

Conserver le texte et les photos fournis, sans réécriture ni recherche complémentaire non demandée. Limiter les vérifications à celles indispensables à la publication : intégrité du texte, images et liens, fonctionnement et affichage ordinateur/mobile. Publier directement et ajouter l’article à l’accueil au moyen du générateur existant ; cette demande explicite d’ajout à l’accueil prévaut sur l’ancienne restriction aux seuls sujets de Nyons pour les articles ainsi fournis. Ne pas redemander une autorisation des photos lorsque le propriétaire les a déjà déclarées autorisées. Limiter le temps passé à ce travail nécessaire, sans multiplier les contrôles déjà concluants. Exception explicite : lorsqu’il confie une mission supplémentaire (recherche, réécriture, carte, tableau, liens ou autre ajout), la réaliser également dans le périmètre demandé. Toute demande ultérieure de brouillon, d’attente ou d’exclusion d’une photo reste prioritaire.


## Accueil — exclusion de Mémoire de France — 1er novembre 2026

Consigne explicite du propriétaire : ne pas mettre les articles de Mémoire de France sur l’accueil. Ils restent dans leurs rubriques et index de villes. Cette consigne remplace l’ajout automatique à l’accueil prévu le 30 octobre pour ces récits. Ne pas les ajouter aux included_paths du générateur d’accueil.


## Publication ciblée des récits validés — 2 novembre 2026

À la demande du propriétaire, simplifier les publications de Mémoire de France : pour une ville déjà créée, utiliser `tools/add_memory_article.py CITY SLUG HTML --plan-only`, puis la même commande sans `--plan-only`. Ce chemin ciblé remplace, pour ce cas précis, l’ancien passage systématique par le générateur de toutes les villes.

Réutiliser la copie de travail existante et synchroniser uniquement les fichiers utiles depuis GitHub, avec leur casse exacte : registre des villes, index de la ville, index de ses parents et sitemap. Ne pas refaire un clone complet pour chaque article. Le script vérifie les canonicals des index et refuse une copie locale incorrecte, un doublon ou une nouvelle ville.

Conserver le texte validé et les photos originales. Contrôler le nouveau récit sur ordinateur et téléphone, la photo, ses liens internes et sa présence dans la ville. Ne pas relancer tous les tests de toutes les villes pour une simple publication déjà préparée. Les audits globaux restent dans le contrôle automatique et pour une modification du classement ou du générateur global.

Publier ensemble le récit, la photo et les seuls index modifiés, avec `Memory-Cities-Only: true`. Confirmer après ouverture de l’URL publique et contrôle de la photo complète. Ne pas changer l’accueil principal lors d’un simple ajout dans Mémoire de France, sauf demande explicite.

## Listes de Mémoire de France — correction du 6 novembre 2026

L'ajout ciblé met désormais à jour les dernières histoires du portail dans la
même opération que la carte de ville, les compteurs et le sitemap. Récupérer
aussi `tools/memory-recent.json` et `tools/memory_recent.py` dans une copie locale
ciblée. Publier tous les fichiers annoncés par le plan, catalogue compris ; ne
pas entretenir manuellement une deuxième sélection de récits récents.

La sélection « Les histoires à découvrir » reste éditoriale. Les dernières
histoires utilisent les vraies dates de publication, jamais la date de
modification. Pour corriger un récit existant et ses cartes, le même outil
accepte `--refresh`, en conservant sa datePublished originale et son URL.

Avant de confirmer, contrôler la présence dans la ville et, pour un récit parmi
les six plus récents, dans le portail Mémoire de France. Le contrôle automatique
`tools/memory_recent.py --check` doit rester stable. Détails et commandes dans
`tools/MEMORY-CITIES.md`.


## Modèle permanent des fiches courantes — 7 novembre 2026

À la demande explicite du propriétaire (« enregistre modele »), la référence des fiches locales courantes et des articles affichés dans les derniers articles de l’accueil est :
https://www.vivreanyons.fr/infos-pratiques-nyons/pharmacie-de-garde-nyons/

Réutiliser le style partagé `/assets/standard-article-layout.css?v=20261107-pharmacie`, avec `standard-article-page` sur body et `wrap has-sidebar feature-layout site-standard-layout` sur le conteneur principal. Ne pas recréer une variante de mise en page pour chaque fiche.

- Sur ordinateur : photographies à gauche dans `aside.feature-media`, article au centre dans `article.feature-story`, menu à droite dans `aside.right-sidebar`.
- Largeur du conteneur : 1 120 px au maximum ; grille `minmax(220px,27%) minmax(0,1fr) 250px`, avec 28 px entre les colonnes. À 1 440 px d’écran, cela donne environ 302 / 512 / 250 px.
- Conserver le grand titre dans le bandeau `.hero`, au-dessus du contenu. Le style partagé règle les titres, le texte et les tableaux.
- Sur mobile : une seule colonne de 350 px dans une fenêtre de 390 px, sans débordement de la page ; conserver le comportement de défilement interne des grands tableaux.
- Conserver les proportions des images : largeur adaptée à leur colonne et hauteur automatique, sans déformation ni recadrage.
- Tableaux : texte de 0,95 rem, interligne de 1,65, en-têtes vert foncé et texte blanc, bordures fines et cellules lisibles. Tableau récapitulatif en haut de l’article ; carte et itinéraire lorsqu’ils sont demandés.
- Garder les textes, les photographies, les liens et les métadonnées de la fiche. Une correction de présentation ne change pas sa date de publication ni son URL.
- Conserver un seul bandeau partenaire, encadré par les marqueurs `nyons-layout-partners:start` et `nyons-layout-partners:end`, après le bandeau de titre et avant main.
- Le bloc Article rédigé pour une fiche doit rester hors du marqueur `data-nyons-seo-auto` : ce marqueur appartient au générateur et peut être reconstruit. Préserver les dates documentées et la sélection « Mis à jour » de l’accueil.
- Avant de confirmer : vérifier uniquement les pages modifiées, une fois sur ordinateur et mobile, puis leur version publiée. Ne pas lancer un audit général ou refaire les recherches pour appliquer ce modèle.

Ce modèle est déjà appliqué à La Grihète, aux Croquettes de Vinsobres, aux Opticiens, au guide des chambres d’hôtes, à Dodo Etc. et à L’Électron Libre. Les récits de Mémoire de France conservent leur modèle spécifique déjà enregistré.


## Mentions éditoriales des témoignages — 1er décembre 2026

À la demande explicite du propriétaire, ne pas afficher ni réintroduire dans les articles les mentions indiquant que les prénoms ont été modifiés, que les témoignages ont été anonymisés ou légèrement reformulés. Lors du retrait de ces mentions, conserver les témoignages, les sources, les réserves factuelles et les précisions pratiques utiles ; ne modifier ni les dates de publication ni les adresses.


## Liens de la rubrique « À découvrir aussi » — 1er décembre 2026

Conserver chaque titre de la liste « À découvrir aussi » comme un vrai lien cliquable. Ne pas supprimer le lien dans cette liste lorsque sa destination apparaît déjà plus haut dans le récit ; cette consigne prévaut sur la déduplication générale pour ce bloc de navigation.


## Images — consigne permanente du 11 décembre 2026

Toujours alléger les images en WebP avant publication. Contrôler leur poids et conserver les proportions ainsi que le cadrage complet de l’image fournie. Privilégier une compression WebP optimisée adaptée au Web, plutôt qu’un WebP sans perte inutilement lourd. Conserver l’original fourni comme source de travail ; ne pas publier le PNG ou JPEG lourd lorsque la version WebP allégée convient.


## Provenance des souvenirs et liens des sources — 15 décembre 2026

Consigne explicite du propriétaire : ne jamais parler de Facebook dans le contenu éditorial des articles. Ne pas publier de mention, d’adresse ou de lien vers Facebook dans le récit, les souvenirs, les sources documentaires, les légendes, les métadonnées ou la FAQ, même si cette provenance figure dans le document fourni. Conserver les souvenirs utiles sans nommer leur plateforme d’origine. Cette consigne remplace les anciennes demandes de conserver les liens de discussion locale lorsqu’ils renvoient à Facebook.

Toutes les sources documentaires conservées doivent comporter un véritable lien HTML cliquable. Vérifier également les URL placées à la fin d’un paragraphe descriptif : ne jamais les laisser comme simple texte. Contrôler cette propriété dans le HTML final avant publication.


## Style d’écriture de Papy Chris — 15 décembre 2026

Le propriétaire demande de retenir comme modèle son texte « Avignon : qui a connu les blousons noirs de la fontaine Pamard, Le Singe Vert et le glacier Cecchini ? » : un ton chaleureux, direct et concret, des détails de la vie quotidienne, des phrases de longueurs variées et des questions qui donnent envie de raconter ses souvenirs. Ne pas inventer de visite personnelle, de témoin ou de scène.

Pour les textes de publication à copier, reprendre les titres et intertitres en caractères gras Unicode comme dans l’exemple (par exemple « ❤️ 𝗔𝗩𝗜𝗚𝗡𝗢𝗡 »), avec quelques émojis utiles ; le corps reste en écriture normale et lisible. Sur les pages du site, restituer ce gras par la typographie des vrais titres HTML, avec un texte lisible et indexable.

Améliorer la qualité d’écriture en retirant les tics de rédaction des modèles de langage : formules toutes faites, répétitions, transitions automatiques, adjectifs promotionnels et conclusions mécaniques. Varier le rythme naturellement, relier les informations et préférer les noms, lieux, horaires, gestes et objets précis. Garder les faits utiles, les réserves et la voix de Papy Chris ; ne pas promettre un résultat de détection ou d’indétectabilité.


## Voix de Papy Chris — référence Les Ramières, 17 décembre 2026

Le propriétaire donne son récit du camping Les Ramières comme nouvelle référence : conversation de pays, anecdotes fournies au marché du jeudi, objets et lieux précis, phrases de longueurs variées, réponses franches et humour discret (« même la lavande doit pousser plus droite »). Garder cette voix sans transformer chaque article en copie du même canevas. Intégrer naturellement les renseignements pratiques et les liens internes utiles ; les tableaux et les cartes servent le lecteur. Éviter les répétitions de mots-clés, les superlatifs sans preuve et les conclusions automatiques. Ne pas inventer d’expérience personnelle ni de conversation. Adapter les renseignements saisonniers aux sources officielles en conservant les URL existantes. Aucun style ne garantit l’indétectabilité d’un texte assisté.


## Référence d’écriture permanente — fromages de Nyons, 17 décembre 2026

Le propriétaire confirme : « mon dernier texte, c’est ma façon d’écrire, il faut toujours écrire comme cela ». Le guide fourni sur les fromageries, le plateau drômois et les accords avec les vins complète la référence des Ramières et sert de modèle permanent pour les nouveaux textes et les réécritures demandées.

Employer le tutoiement et la voix de Papy Chris : des mots courants, des détails précis, des phrases de longueurs variées, des questions naturelles et des conseils francs. Raconter à partir des gestes et des choses : le panier du marché, le Picodon, le pain à tartiner, le troupeau, la traite, le moulage, le salage. Les phrases courtes apportent leur information (« Prévois du pain pour tartiner »), sans devenir un tic répété. L’humour reste discret.

Conserver les adresses, les noms utiles, les horaires, les réserves et les nuances ; intégrer les liens internes et les tableaux quand ils aident à choisir ou à préparer une sortie. Éviter les envolées publicitaires, les transitions toutes faites, les répétitions de mots-clés et les conclusions automatiques. Ne pas inventer d’expérience personnelle, d’anecdote ou de renseignement pour imiter cette voix. Les articles déjà validés et fournis pour publication gardent leur texte, sauf réécriture demandée.


## Accueil — rappel impératif du 1er janvier 2027

Le propriétaire confirme : ne pas afficher les articles de Mémoire de France qui ne parlent pas de Nyons dans le bloc des derniers articles de l’accueil. Les récits d’Aix-en-Provence, Avignon, Marseille et des autres villes restent dans leurs rubriques et leurs index. Un récit consacré à Nyons peut rester admissible.

Conserver cette exclusion pour les prochains textes, même lorsque le pack SEO fourni contient « Accueil », « Publication prévue : Accueil » ou un « Extrait pour l’accueil ». Ces mentions standard ne remplacent pas cette consigne. Ne pas ajouter de récit hors Nyons aux included_paths ; la sélection manuelle ne doit pas contourner le filtre du générateur.
