# Plugin Useful Agents pour les fondateurs : journal des modifications

## 1.0.2 (2026-11-26)
Corrections issues du deuxième examen (éditions anglaise et française).

**Graphiques**
- Les devises écrites en lettres (FCFA, CHF, MAD…) sont placées après le nombre et ne sont jamais coupées en fin de ligne : « 50 M FCFA » en français, « 50M FCFA » en anglais.
- Graphiques en français : les mots ne sont plus coupés au mauvais endroit, « (à vérifier) » et « (hypothèse) » restent sur une seule ligne, les apostrophes sont typographiques (’) et les messages de vérification sont en français.
- Graphique de Porter : les flèches latérales sont plus longues et plus visibles.
- Piste de trésorerie : les événements de financement sont tracés en gris, pour qu’on ne les confonde pas avec un scénario.
- Graphique en cascade de l’économie unitaire : le pourcentage peut être calculé sur les revenus de la plateforme plutôt que sur le prix brut, et l’étiquette indique sur quoi il est calculé.
- Graphique des questions difficiles : chaque fiche peut montrer la question, ce qu’elle teste, la réponse et quoi faire si l’on n’est pas encore prêt.
- Étiquettes du diagramme de Gantt mieux placées, tableaux de maturité et de suivi ajustés à leur texte, plus d’entrée « Aucune » vide dans la légende de la légitimité, colonnes de la chaîne de valeur alignées.
- Nouvel outil qui applique la typographie française au texte Markdown produit par du code.
- Graphiques en français : l’argent disponible est désigné par « Trésorerie » (compris au Québec comme en France) plutôt que par « Encaisse », par exemple « Trésorerie nulle ».
- Diagrammes à barres en français : les étiquettes de valeur suivent le même format compact que les autres montants, sans décimales imposées (« 99,3 M FCFA », « 120 M FCFA »).
- Graphique des questions difficiles : les fiches en 3 ou 4 parties ont pour en-têtes QUESTION / RÉPONSE ; les fiches en 2 parties gardent OBJECTION / RÉPONSE PRÉPARÉE.

**Compétences**
- La devise, le format des nombres et le vocabulaire suivent le pays de l’utilisateur. Français : français québécois par défaut ; français standard international et devise locale pour la France, la Belgique, la Suisse et l’Afrique. Anglais : l’orthographe de l’utilisateur (américaine, britannique ou canadienne) et sa devise locale.
- Édition française : règles de typographie plus claires, avec des exemples (dont le texte en gras suivi d’un deux-points), et apostrophes typographiques partout.
- Planification financière : une seule définition pour chaque cas (plan, revenus stables, hausse des coûts). La date de début de la levée concorde maintenant avec la durée d’une ronde (commencer quand il reste la durée de la ronde plus 6 mois de piste ; 12 mois par défaut). Ajout d’un jalon par défaut pour la ronde suivante, marqué comme hypothèse.
- Modèle d’affaires : risque lié au statut des travailleurs (salarié ou travailleur indépendant) dans les places de marché, liste de mise à l’épreuve, et pourcentages du graphique en cascade calculés sur les revenus de la plateforme.
- Analyse d’occasions d’affaires : nom uniforme « les 7 sources d’innovation de Drucker » et étape PEST dans l’analyse. Édition française : « occasion d’affaires » partout.
- Pitch : indique quel type de légitimité bâtit chaque diapositive, utilise le graphique des questions difficiles en 4 parties et le même jalon de ronde suivante que la planification financière.
- Opérations : les pouvoirs de décision sont présentés sous forme de tableau.
- Planification financière et pitch : le jalon par défaut de la ronde suivante est choisi dans la devise du fondateur, selon son secteur et son marché (par exemple le seuil de rentabilité, un rythme de revenus, ou un indicateur de remboursement ou de portefeuille pour des prêteurs), et marqué comme hypothèse. La référence de la série A pour un logiciel aux États-Unis n’est plus qu’un exemple pour un logiciel financé par du capital de risque.
- Règle de la devise : quand la levée se fait dans une autre devise que celle des activités (par exemple une entreprise ghanéenne qui lève des dollars américains), la levée est exprimée dans la devise des investisseurs, l’équivalent local est donné une seule fois et le taux de change est marqué « (hypothèse) » ou « (à vérifier) ».
- Modèle d’affaires : l’exemple d’économie unitaire est maintenant une place de marché neutre de tutorat (les parents paient 40 l’heure, le tuteur reçoit 30).
- Modèle d’affaires (édition française) : statut des travailleurs formulé de façon neutre, « salarié ou travailleur indépendant » (« travailleur autonome » au Québec) ; le terme « préposé » est retiré.

## 1.0.1 (2026-11-26)
**Première édition française** (`entrepreneur-plugin-fr-1.0.1.plugin`), publiée en parallèle de l'édition anglaise. Les deux éditions ont les mêmes compétences et les mêmes fonctionnalités.

Corrections issues de la trousse d'examen des résultats du fondateur (Output Review Pack).

**Graphiques**
- Vérifications automatiques renforcées : texte qui touche le bord d'un encadré, étiquettes superposées, texte qui traverse des cercles et des formes, légendes qui masquent des courbes, étiquettes d'axe qui se chevauchent.
- Nouvel organigramme (`org_chart`). Le graphique de piste de trésorerie peut comparer plusieurs scénarios sur un même graphique. Le graphique « faire ou faire faire » gagne une option HYBRIDE.
- Valeurs par défaut plus claires : mois du diagramme de Gantt numérotés à partir de 1 ; cercles de taille du marché marqués « pas à l'échelle » ; valeurs du graphique en cascade formatées une par une ; noms de la triple hélice placés à l'intérieur de leurs cercles ; fiches d'objections dimensionnées selon leur texte.
- Documents Word : les tableaux et les figures peuvent être cités par leur nom et reçoivent automatiquement le bon numéro.

**Compétences**
- Une seule règle d'étiquetage : « (hypothèse) » pour une valeur par défaut que le plugin a fournie, « (à vérifier) » pour un fait qu'il n'a pas pu vérifier.
- Les réponses en conversation sont plus courtes par défaut (environ 400 à 800 mots, verdict en premier), et chaque chiffre est recalculé avec du code.
- La stratégie de propriété intellectuelle demande si l'invention a été rendue publique et traite des conditions de licence universitaires.
- La planification financière demande les dépenses prévues après la levée de fonds et dimensionne la ronde de financement en conséquence.
- Le lancement de l'entreprise traite de l'engagement inégal des fondateurs, de la reconnaissance du travail passé et des clauses de propriété intellectuelle liées à l'emploi principal.
- Les opérations traitent des pouvoirs de décision et de l'étendue de la supervision, avec des effectifs corrigés pour chaque stade de croissance.
- Le pitch ajoute les investisseurs d'impact, l'utilisation des fonds et des consignes cohérentes pour une présentation de 12 diapositives.
- La mise en marché ajoute un graphique de plan sur 12 mois et une définition plus claire de la taille du marché.
- Suppression des contradictions entre les fichiers des compétences et leurs références.

## 1.0.0 (2026-11-24) — première version commerciale, en attente de l'approbation du fondateur
- Version en anglais seulement. Une édition française devait suivre séparément (elle est parue avec la version 1.0.1).
- Retrait de la compétence propre à une région. Les 10 compétences sont toutes indépendantes de tout territoire.
- **Correction :** chaque compétence renvoyait à un fichier `references/frameworks.md` inexistant. Chacune renvoie maintenant à son propre fichier de référence.
- Ajout du champ `name` dans les métadonnées (frontmatter) de chaque compétence.
- `venture-launch` : structures juridiques génériques (ajout de la LLC, ou limited liability company, et de la société fermée à responsabilité limitée, ou private limited company) et note « adaptez à votre territoire ».
- `financial-planning` : ajout d'une note « adaptez à votre territoire » pour la fiscalité, la paie, les subventions et les normes comptables.
- `ip-strategy` : remplacement de la liste des offices nationaux de brevets par des outils de recherche gratuits couvrant plusieurs territoires, et par la mention « votre office national ou régional, ou la voie du PCT ». Atténuation de l'affirmation sur le délai de grâce.
- Nettoyage du contenu : reformulation d'une définition citée mot pour mot, retrait des codes de séances de cours, correction d'attributions (Rogers, Levinson).
- **Nouvelle compétence `venture-report` :** produit en une seule passe le plan de réussite complet (11 sections, sommaire exécutif, annexe des faits) sous forme de document Word.
  - `figkit.py` : 28 types de figures dans un même style adapté aux personnes daltoniennes. Fonds blancs, texte d'au moins 8 pt, étiquettes à retour à la ligne.
  - Vérifications automatiques des figures : texte trop petit, éléments coupés, étiquettes qui se chevauchent, texte qui traverse des courbes.
  - `docx_builder.py` : figures numérotées avec une description en 3 parties (ce qu'elle montre / comment la lire / ce qu'il faut en retenir).
  - `qa_report.py` : vérifie la transparence, l'arrière-plan et l'ordre des légendes, et produit le rendu de chaque page pour une vérification visuelle.
  - `figure-catalog.md` : les graphiques exigés pour chaque section, les données dont chacun a besoin et ce que sa description doit dire.
- **`venture-report` réécrite sous forme de plan d'affaires** (après l'examen par le fondateur de l'essai sans exemple n° 1, « zero-shot ») :
  - Structure standard de plan d'affaires (15 sections et annexes). Les cadres d'analyse alimentent l'analyse à titre de preuves ; les outils FFOM (SWOT), PEST, WEF et pitch passent en annexe.
  - Le fil narratif est rédigé en premier ; chaque section suit l'enchaînement affirmation → argument → figure introduite par son numéro → interprétation → transition vers la section suivante.
  - Budgets de 8 000 à 11 000 mots pour le corps du texte.
  - Légendes réduites à une ligne « comment la lire » ; l'interprétation passe dans le texte.
  - Vérifications de rédaction dans `qa_report.py` : texte suivi par section et par figure, proportion de puces, sections qui commencent par du texte suivi, chaque figure citée avant d'apparaître.
  - Nouvelle figure `risk_matrix` ; sections registre des risques et utilisation des fonds.
- **Navigation dans le rapport** (après l'examen par le fondateur de l'essai sans exemple n° 2) :
  - Table des matières intégrée de Word (niveaux 1 et 2) avec numéros de page, calculés par un rendu en deux passes.
  - Numéros de page dans le pied de page.
  - Sous-sections numérotées standard pour chaque section ; le rapport est rédigé une sous-section à la fois.
  - Titres de tableaux numérotés.
  - Vérifications de qualité pour tous ces éléments.
- **Corrections issues de l'essai en environnement vierge n° 3** (un nouvel agent n'utilisant que les fichiers du plugin) :
  - Les largeurs de colonnes des tableaux s'affichent maintenant dans tous les visualiseurs.
  - Les axes monétaires ne répètent jamais une étiquette (`$1.0k / $1.2k`).
  - Le symbole « $ » dans le texte des graphiques s'imprime tel quel.
  - Vérification des chevauchements plus stricte.
  - Les entrées de la table des matières ne sont plus comptées comme du texte suivi.
  - Budgets de mots et cible de pages harmonisés (10 500 à 13 000 mots, 50 à 65 pages).
  - Documentation ajoutée : titres des annexes, arrondi des nombres, projet ou équipe sans nom, « délai de récupération par client ».
- **Titres courts** (examen du fondateur) : les titres des sections et des sous-sections sont des titres descriptifs courts (5 mots au plus / 7 mots au plus), sans deux-points et sans affirmation ; l'affirmation passe dans le premier paragraphe. Le contrôle de qualité rejette les titres trop longs ou comportant un deux-points.
- **Styles de titres** (examen du fondateur) : hiérarchie de tailles claire. Sections en 22 pt bleu, sous-sections en 15 pt, troisième niveau en 12,5 pt gris, corps du texte en 11 pt, une seule police partout (conflit avec les polices du thème supprimé). Numérotation normalisée automatiquement : « 1. Titre », « 1.1 Titre », « Annexe A. Titre ».
- **Style maison « C »** (choix du fondateur, fondé sur APA 7 et sur Practical Typography de Butterick) :
  - Corps du texte en Century Schoolbook 11 pt ; titres en Franklin Gothic, presque noirs, 16 / 13 / 11,5 pt.
  - Aucun bleu dans les titres, les légendes, le titre de la table des matières ni les encadrés.
  - Les deux polices sont fournies avec Microsoft Office sur Mac et Windows.
- **Corrections issues de l'essai n° 4** (consigne courte, sans pays) :
  - Demande le pays de lancement lorsque la consigne n'en mentionne aucun ; sinon, rédige un plan indépendant de tout territoire.
  - Règle de recherche et de citation des sources.
  - Vérification du débordement des encadrés ; marges automatiques des graphiques ; `cash_runway(low_from=…)` ; graphique en cascade qui gère les décimales.
  - Budgets de mots par section appliqués par le contrôle de qualité.
  - Lignes d'en-tête de tableau répétées ; `next_table_number()` ; définitions du délai de récupération.
- **La longueur suit le contenu** (examen du fondateur) : les nombres de mots sont des indications de profondeur, pas des cibles.
  - Les consignes interdisent le remplissage ; chaque paragraphe doit apporter un fait, une raison, un chiffre, un risque ou une décision.
  - Le contrôle de qualité émet seulement un avertissement lorsqu'une section est très en deçà de sa longueur habituelle.
  - Le contrôle de qualité rejette seulement une simple galerie de figures : moins de 80 mots d'analyse par figure, ou moins de 3 000 mots au total.
- **Essai 4 (compétences individuelles) et essai 5 (aiguillage en conditions réelles)** — voir docs/TEST4_SINGLE_SKILLS.md :
  - Les 10 compétences utilisent la boîte à outils de graphiques et le style maison Word.
  - Règles communes pour demander ou supposer, pour la recherche et pour la mise en forme.
  - Lacunes de contenu comblées (répartition de l'actionnariat, modèles de places de marché, partage entre brevet et secret commercial, ordre du pitch, règles de piste de trésorerie et de levée de fonds, estimation de marché en B2B, produits minimums viables matériels, option hybride « faire ou faire faire »).
  - Description de `financial-planning` réécrite en langage courant.
  - 10 corrections de graphiques.
  - Édition gratuite produite par script, avec son propre libellé et sa propre boîte à outils.
- **Demander avant de supposer** (décision du fondateur) :
  - Toutes les compétences posent des questions sur les faits que seul l'utilisateur connaît (pays, clientèle cible, stade, budget, équipe, prix, objectifs, contraintes), dans un seul message d'au plus 5 questions, chacune accompagnée d'une raison et d'une valeur par défaut.
  - Les faits qui existent dans le monde sont recherchés, jamais demandés ni devinés.
  - Hypothèses seulement lorsqu'il est impossible de poser la question à l'utilisateur, qu'il demande de continuer ou que la réponse ne changerait rien.
  - `venture-report` pose ses questions avant toute analyse.
  - Vérifié : trois demandes auxquelles il manquait du contexte ont chacune reçu des questions ciblées ; une demande au contexte complet a reçu une réponse directe.
- Édition gratuite : `opportunity-analysis` seulement.
