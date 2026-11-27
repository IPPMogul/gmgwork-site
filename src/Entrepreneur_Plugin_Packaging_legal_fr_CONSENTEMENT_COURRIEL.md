# Trousse de consentement aux courriels : Plugin Useful Agents pour les fondateurs

> Trousse interne, à ne pas publier telle quelle. Conçue en fonction de la Loi canadienne anti-pourriel (LCAP) et du RGPD (Règlement général sur la protection des données) de l'Union européenne et du Royaume-Uni. Les crochets indiquent des éléments à remplir (voir PLACEHOLDERS.md). Les accolades, comme {prénom}, indiquent des champs de fusion que votre outil d'envoi remplit.

## Termes définis

- **Courriel commercial :** un courriel qui incite les gens à acheter quelque chose (nouvelles accompagnées d'offres, annonces de lancement, conseils qui font la promotion du Plugin, proposition de passer à l'édition payante adressée aux utilisateurs de l'Édition gratuite). La LCAP parle de « message électronique commercial ».
- **Courriel transactionnel :** un courriel qui sert uniquement à conclure ou à faciliter une chose que la personne a déjà demandée (reçu, lien de téléchargement, avis de mise à jour d'une version qu'elle possède, réponse du soutien).
- **Case d'adhésion :** une case à cocher qui est **décochée par défaut**. La personne doit la cocher elle-même.
- **Preuve de consentement :** la preuve de qui a consenti, quand, où et à quel texte.

## 1. Case d'adhésion au moment du paiement

À placer sous la case d'acceptation des conditions. Gardez-la distincte : la commande doit pouvoir être passée, que la case soit cochée ou non.

> ☐ Oui, envoyez-moi par courriel des conseils, des nouvelles et des offres au sujet du Plugin Useful Agents pour les fondateurs de la part de [nom légal du vendeur], [adresse], [courriel du soutien]. Je peux me désabonner en tout temps.

Si la page de paiement du Revendeur ne permet pas d'afficher une case de marketing personnalisée avec ce texte, ou ne transmet pas la réponse à votre outil d'envoi, n'ajoutez pas les acheteurs à la liste de marketing. Envoyez-leur uniquement des courriels transactionnels, et invitez-les à s'inscrire au moyen d'un lien dans le reçu ou dans le premier courriel de mise à jour.

## 2. Case d'adhésion sur le formulaire de téléchargement de l'Édition gratuite

Le téléchargement doit fonctionner, que la case soit cochée ou non. Ne faites pas du consentement au marketing une condition du téléchargement gratuit.

> Courriel : ________
> ☐ Oui, envoyez-moi aussi par courriel des conseils, des nouvelles et des offres au sujet du Plugin Useful Agents pour les fondateurs, y compris l'édition payante, de la part de [nom légal du vendeur], [adresse], [courriel du soutien]. Je peux me désabonner en tout temps.
> **Obtenir l'Édition gratuite** (bouton)
>
> Nous utilisons votre adresse courriel pour vous envoyer le lien de téléchargement. Consultez notre Politique de confidentialité ([URL de la Politique de confidentialité]).

## 3. Courriel de confirmation (double confirmation d'adhésion)

À envoyer uniquement aux personnes qui ont coché une case d'adhésion. Ajoutez-les à la liste de marketing seulement après qu'elles ont cliqué sur le lien de confirmation.

> **Objet :** Veuillez confirmer votre abonnement
>
> Bonjour {prénom},
>
> Vous avez demandé à recevoir des conseils, des nouvelles et des offres au sujet du Plugin Useful Agents pour les fondateurs de la part de [nom légal du vendeur].
>
> **Confirmer mon abonnement** (bouton)
>
> Si vous n'avez pas fait cette demande, ignorez ce courriel. Nous ne vous écrirons plus.
>
> Vous pouvez vous désabonner en tout temps au moyen du lien qui figure au bas de chaque courriel.
>
> (Pied de page obligatoire, section 4)

Si votre outil d'envoi ne connaît pas le prénom, utilisez simplement « Bonjour, ».

La double confirmation d'adhésion n'est pas exigée par la LCAP, mais elle fournit une preuve solide du consentement et constitue une bonne pratique au regard du RGPD.

## 4. Pied de page obligatoire de chaque courriel commercial

> Vous recevez ce courriel parce que vous avez demandé à recevoir des nouvelles du Plugin Useful Agents pour les fondateurs le {date d'inscription}.
>
> [nom légal du vendeur] (Plugin Useful Agents pour les fondateurs) · [adresse] · [courriel du soutien] · [URL du site Web]
>
> Se désabonner (lien) · Politique de confidentialité (lien vers [URL de la Politique de confidentialité])

Règles applicables au pied de page :
- Le **nom de l'expéditeur** doit vous identifier (ainsi que le nom commercial sous lequel vous exercez vos activités, s'il est différent).
- L'**adresse postale** doit être une adresse postale réelle où vous recevez du courrier. Une case postale ou une adresse de réacheminement du courrier que vous consultez est une solution courante pour ne pas publier votre adresse résidentielle.
- Indiquez au moins un **moyen de communication** : courriel, formulaire Web ou téléphone.
- Le **lien de désabonnement** doit fonctionner en un ou deux clics, sans connexion à un compte et sans frais.
- Traitez chaque désabonnement **dans un délai de 10 jours ouvrables**. La plupart des outils d'envoi le font instantanément : activez cette option.
- Les coordonnées et le lien de désabonnement doivent rester fonctionnels pendant **au moins 60 jours** après l'envoi du courriel.

**Avis de mise à jour et autres courriels qui n'exigent pas de consentement :** mettez-y le même pied de page complet, y compris le lien de désabonnement. C'est le choix prudent : certains de ces messages sont exemptés de l'exigence de consentement, mais doivent quand même vous identifier et offrir un moyen de se désabonner. Les reçus envoyés par le Revendeur portent le pied de page du Revendeur.

## 5. Transactionnel ou commercial

| Courriel | Type | Consentement requis ? |
|---|---|---|
| Reçu et lien de téléchargement | Transactionnel (envoyé par le Revendeur) | Non |
| Lien de téléchargement de l'Édition gratuite | Transactionnel | Non |
| Avis de mise à jour 1.x aux acheteurs (« La version 1.0.2 est sortie, téléchargez-la ici ») | Transactionnel, s'il ne contient que la mise à jour | Non (utilisez le pied de page complet de la section 4) |
| Réponses du soutien | Transactionnel | Non |
| Avis de mise à jour qui fait aussi la promotion de la version 2 ou d'un autre produit | Commercial | **Oui** |
| Annonces de lancement, infolettres, conseils, offres | Commercial | **Oui** |
| Offre de passer à l'édition payante adressée aux utilisateurs de l'Édition gratuite | Commercial | **Oui** |

Gardez les courriels transactionnels exempts de toute promotion. Si vous y ajoutez une offre, le courriel devient commercial et exige un consentement.

La LCAP permet aussi un « consentement tacite » pendant une période limitée après un achat. La présente trousse n'y a pas recours : utilisez uniquement le consentement exprès, ce qui est plus simple et convient aussi au RGPD.

## 6. Tenue des dossiers

En vertu de la LCAP, l'expéditeur doit être en mesure de prouver le consentement. Conservez, pour chaque abonné :
- l'adresse courriel ;
- la date et l'heure de l'adhésion et de la confirmation (clic de double confirmation) ;
- le formulaire utilisé (paiement, formulaire de l'Édition gratuite, autre) et son URL ;
- le texte d'adhésion exact affiché à ce moment (conservez une copie datée de chaque version) ;
- l'adresse IP, si votre outil d'envoi l'enregistre ;
- la date de désabonnement, le cas échéant.

Conservez les preuves de consentement pendant 3 ans après le désabonnement de la personne [par défaut — à modifier au besoin], et tenez une liste d'exclusion des adresses désabonnées afin de ne jamais les réinscrire. La plupart des outils d'envoi enregistrent tous ces éléments : exportez-en une copie tous les 3 mois.

N'achetez pas, ne louez pas et n'importez pas de listes d'adresses courriel. N'ajoutez pas les personnes qui vous ont écrit pour obtenir du soutien, ni celles qui ont acheté avant l'existence de la case d'adhésion, à moins qu'elles ne s'inscrivent elles-mêmes.

## 7. Lien vers la Politique de confidentialité

Chaque formulaire et chaque courriel renvoient à la Politique de confidentialité, qui explique la liste d'envoi (section 4 de la politique) et comment se désabonner.
