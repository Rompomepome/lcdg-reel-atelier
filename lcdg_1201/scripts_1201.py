"""Reels du 01/12/2026, tirés de trois dossiers du Cercle du 25/11/2026 (PDF transmis par Romain le 01/12, lus en
entier) : « Cholestérol : la HAS abandonne les cibles de LDL, ce qui change », « Installation : l'enquête Mobilis
interroge 20 443 généralistes », « Téléconsultation : orienter un patient sans perdre le suivi ».

Demande de Romain, le 01/12 : « maintenant fais les 3 reels pour le Cercle des généralistes ». Formats : 9:16 rendu
par render.py, 4:5 tiré par recadrage, pas de carré (01/12/2026). Méthode : CLAUDE.md, « La chaîne complète ».
Romain, le 01/12 (Medadom) : « les infos qu'on dit doivent être récentes » : aucune donnée antérieure à 2026 à
l'écran, hormis ce que la recommandation du 19/11/2026 cite elle-même.

Sources relues à la source officielle le 01/12/2026 (dossier sources/) :
- HAS, « Risque cardiovasculaire global : évaluation et prise en charge en médecine de premier recours »,
  recommandation adoptée le 15/10/2026, mise en ligne le 19/11/2026 (has_recommandation_*.txt), annexe statines P1,
  synthèse de l'avis du groupe de lecture (prévention primaire) ;
- Sénat et HAS (référentiel téléconsultation) : vérifiés par un agent le 01/12 (voir verif_1201.md) ;
- service-public.fr, irdes.fr, conseil-national.medecin.fr, Légifrance : hors d'atteinte de la session cloud ; faits
  repris du dossier, recoupés par recherche web (voir verif_1201.md).

    python scripts_1201.py"""
import json
import os
import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

EP = Path(r"C:\Users\NR SMART\tools\lcdg-reel\episodes")
if not EP.exists():
    EP = Path(os.environ.get("LCDG_EPISODES", Path(__file__).resolve().parents[2] / "lcdg-reel" / "episodes"))
NB, AP = "\u00a0", "\u2019"
BANDEAU = f"L{AP}analyse complète | sur *notre site*"

# ------------------------------------------------------------------ 1. Cholestérol (PDF p. 1 à 4)
# Relecture indépendante du 01/12 (7 erreurs, corrigées) : couverture fausse hors contexte (seule la HAS abandonne les
# cibles), champ coupé (hors 1re année après un SCA ou une revascularisation), « relatif » coupé sur l'aspirine,
# « déjà sous aspirine » sans « en prévention primaire », « il » ambigu au bloc 8, objectif ESC coupé (réduction de
# moitié) ; le vrai pourquoi (R30, données insuffisantes) remplace « les cibles visent le cardiologue ».
CHOLESTEROL = {
    "slug": "cholesterol-cibles-ldl", "date": "2026-11-25", "rubrique": "clinique", "label": "Cholestérol",
    "sous_titre": f"Pour la HAS, vos patients n{AP}ont *plus de cible*",
    "appel": f"Nos 2{NB}recommandations{NB}:", "voix_off": "homme_age", "badge": "Médecins traitants",
    "bandeau": BANDEAU, "son_limite_db": -4.0,
    "blocs": [
        {"duree": 3.0, "texte": None, "fichier": "B0.mp4", "requete": "stethoscope blood test report desk bright"},
        # p. 1, SITUATION ; page has-sante.fr (mise en ligne le 19/11/2026, capturée pour le plan) ; HAS R30 et
        # l. 1105-1107, 1228-1230 (ni en prévention primaire, ni en secondaire) ; l. 685-686 : la 1re année après un
        # syndrome coronarien aigu ou une revascularisation n'est pas abordée
        {"duree": 11.0, "fichier": "B1.mp4", "requete": "doctor hands writing prescription desk daylight",
         "texte": f"Médecins traitants{NB}: la HAS ne fixe *plus de cible* de LDL. | "
                  f"Sa recommandation est en ligne *depuis le 19{NB}novembre*. | "
                  f"Ni en primaire, ni en secondaire *après la 1re{NB}année*.",
         "voix": "[matter-of-fact] Médecins traitants : la H.A.S. ne fixe plus de cible de L.D.L. | Sa recommandation "
                 "sur le risque cardiovasculaire est en ligne depuis le dix-neuf novembre. | Ni en prévention "
                 "primaire, ni en prévention secondaire, au-delà de la première année après un syndrome coronarien "
                 "aigu ou une revascularisation.",
         "insert": {"type": "ordonnance", "titre": "Ordonnance", "marque": "HAS", "lignes": [
             {"label": "Statine", "note": "décision partagée", "temps": 0}],
             "pied": "Sans cible de LDL", "temps_pied": 0}},
        # HAS R30 : « En raison de données insuffisantes, il n'est pas possible d'établir une recommandation en faveur
        # de l'utilisation du LDL cholestérol comme cible du traitement » ; l. 1105-1107 : pas de données probantes
        # démontrant « l'efficacité d'un traitement à cible de LDL cholestérol versus un traitement à dose fixe » ;
        # l. 383-384 : la recommandation, « destinée à la médecine de premier recours, privilégie une démonstration de
        # bénéfice clinique direct »
        {"duree": 12.0, "fichier": "B2.mp4", "requete": "doctor reading medical document hands",
         "texte": f"Pourquoi{NB}? *Aucune étude* ne démontre… | "
                  f"qu{AP}un traitement à cible fait mieux *qu{AP}une dose fixe*. | "
                  f"Écrite pour le premier recours, elle privilégie *le bénéfice clinique*.",
         "voix": "[thoughtful] Pourquoi ? Faute de données : aucune étude ne démontre… | qu’un traitement à cible de "
                 "L.D.L. fait mieux qu’un traitement à dose fixe. | Écrite pour le premier recours, la recommandation "
                 "privilégie le bénéfice clinique direct.",
         "insert": {"type": "choix", "lignes": [
             {"label": "Traitement à cible : pas de preuve", "ok": False, "temps": 1},
             {"label": "Bénéfice clinique démontré", "ok": True, "temps": 2}]}},
        # Bloc « relecteurs » (synthèse de l'avis du groupe de lecture : « Pas de cible pas de résultats. ») retiré le
        # 01/12 pour la durée (2 min 26 estimées) : le reel garde le contenu clinique ; repris dans la légende.
        # HAS R21 (recommandation faible) : « proposer un traitement par statine en prévention primaire chez le patient
        # à risque cardiovasculaire (avec au moins un facteur de risque cardiovasculaire en plus de l'âge) », en
        # décision partagée ; l. 1139 : « Plus le risque cardiovasculaire initial du patient est élevé, plus le
        # bénéfice clinique attendu est important » ; p. 3, CE QUI POSE QUESTION : « La HAS ne fixe aucun seuil »
        {"duree": 13.0, "fichier": "B4.mp4", "requete": "pharmacist hands pill box counter daylight",
         "texte": f"En prévention primaire, la statine se propose en *décision partagée*… | "
                  f"dès *un facteur de risque* en plus de l{AP}âge. | "
                  f"Mais à partir de *quel risque*{NB}? | "
                  f"La HAS ne fixe *aucun seuil*.",
         "voix": "En prévention primaire, la H.A.S. recommande, faiblement, de proposer une statine en décision "
                 "partagée… | au patient qui a au moins un facteur de risque cardiovasculaire en plus de l’âge. | "
                 "[curious] Mais à partir de quel niveau de risque ? | La H.A.S. ne fixe aucun seuil.",
         "insert": {"type": "choix", "lignes": [
             {"label": f"Au moins 1 facteur de risque en plus de l{AP}âge", "ok": True, "temps": 1},
             {"label": "Un seuil de risque", "temps": 2}]}},
        # annexe statines P1 (l. 129) : événements coronariens, risque de base 42,5/1 000, effet absolu -12,3/1 000,
        # NNT 81 ; p. 2 : « soit 1 événement évité pour 81 patients traités »
        {"duree": 6.0, "type": "chiffre", "valeur": 81, "suffixe": f"{NB}patients",
         "legende": f"traités par statine dans les essais, en prévention primaire, pour *1 événement* coronaire évité",
         "fichier": "B5.mp4", "requete": "pill bottle on kitchen table morning light",
         "voix": "Le bénéfice ? Selon la H.A.S., dans les essais, il faut traiter quatre-vingt-un patients par "
                 "statine, en prévention primaire, pour éviter un événement coronaire."},
        # HAS R40 (recommandation forte contre) ; l. 1480-1482 : « réduction relative de 13 % des évènements
        # cardiovasculaires cliniques, mais […] augmentation de 38 % des hémorragies sévères »
        {"duree": 12.0, "fichier": "B6.mp4", "requete": "aspirin tablets blister close up daylight",
         "texte": f"L{AP}aspirine en prévention primaire{NB}: *la HAS dit non*. | "
                  f"L{AP}aspirine réduit de 13{NB}% les événements cardiovasculaires… | "
                  f"mais augmente de *38{NB}% les hémorragies* sévères.",
         "voix": "[serious] L’aspirine en prévention primaire ? La H.A.S. recommande fortement de ne pas la prescrire. "
                 "| En valeur relative, l’aspirine réduit de treize pour cent les événements cardiovasculaires… | "
                 "mais elle augmente de trente-huit pour cent les hémorragies sévères.",
         "insert": {"type": "ticket", "titre": "Aspirine, prévention primaire (en relatif)", "lignes": [
             {"label": "Événements cardiovasculaires", "valeur": f"−13{NB}%", "ok": True, "temps": 1},
             {"label": "Hémorragies sévères", "valeur": f"+38{NB}%", "ok": False, "temps": 2}]}},
        # p. 3, CE QUI POSE QUESTION : « Que faire des patients déjà sous aspirine en prévention primaire ? La
        # recommandation dit de « ne pas prescrire » ; elle ne dit pas comment ni quand arrêter un traitement en cours »
        {"duree": 10.0, "fichier": "B7.mp4", "requete": "senior man kitchen glass of water pill daylight",
         "texte": f"Et vos patients *sans antécédent*, déjà sous aspirine{NB}? | "
                  f"La recommandation ne dit ni quand, ni *comment l{AP}arrêter*.",
         "voix": "[curious] Et vos patients qui prennent déjà de l’aspirine en prévention primaire ? | La "
                 "recommandation dit de ne pas la prescrire… mais ni comment, ni quand, arrêter un traitement en "
                 "cours.",
         "insert": {"type": "sablier", "pilules": [
             {"texte": "Ne pas prescrire", "temps": 0},
             {"texte": f"Arrêter{NB}: quand, comment{NB}?", "ton": "rouge", "temps": 1}]}},
        # p. 3, IMPACT : « généraliste et cardiologue peuvent proposer au même patient 2 conduites : aucune cible d'un
        # côté, un LDL sous 1,4 mmol/L de l'autre chez un patient à risque très élevé, selon le tableau comparatif de
        # la HAS » ; HAS l. 2385 (ESC/EAS 2025) : « < 1,4 mmol/L et réduction ≥ 50 % si risque très élevé »
        {"duree": 12.0, "fichier": "B8.mp4", "requete": "doctor desk telephone call hands notes",
         "texte": f"Et face *au cardiologue*{NB}? | "
                  f"Le même patient peut recevoir *deux conduites*. | "
                  f"Aucune cible d{AP}un côté… | "
                  f"de l{AP}autre, un LDL *sous 1,4{NB}mmol/L*… | "
                  f"réduit de moitié, si le risque est *très élevé*.",
         "voix": "[curious] Et face au cardiologue ? | Le même patient peut recevoir deux conduites. | Aucune cible d’un "
                 "côté… | et de l’autre, selon les recommandations européennes, un L.D.L. sous un virgule quatre "
                 "millimole par litre… | et réduit au moins de moitié, si le patient est à risque très élevé.",
         "insert": {"type": "duel", "cartes": [
             {"date": "Généraliste", "texte": "Aucune cible de LDL", "temps": 2},
             {"date": "Cardiologue", "texte": f"LDL < 1,4{NB}mmol/L, −50{NB}%", "temps": 3}]}},
        # la promesse : les 2 recommandations (patients sans antécédent sous aspirine ou oméga-3 ; après infarctus ou
        # AVC, statine à dose efficace et aspirine)
        {"duree": 7.0, "fichier": "B9.mp4", "requete": "notebook pen desk window light morning",
         "texte": f"Alors, *que faire* au cabinet{NB}? | "
                  f"Nos *2{NB}recommandations* sont sur le site.",
         "voix": "[curious] Alors, que faire au cabinet ? | Nos deux recommandations sont sur le site du Cercle.",
         "insert": {"type": "verrou", "n": 2}},
    ]}

# ------------------------------------------------------------------ 2. Mobilis (PDF p. 1 à 4)
# Dates de l'enquête : la page actuelle du communiqué de l'Ordre (mis à jour le 19/11/2026) dit « du 23 novembre au
# 17 décembre 2026 » (relevé par recherche web, le site est hors d'atteinte) ; une copie plus ancienne disait du 19/11
# au 15/12. Le reel dit « jusqu'au 17 décembre », selon l'Ordre.
# Relecture indépendante du 01/12 (9 erreurs, corrigées) : « il » ambigu, « Mobilis » jamais dit, « échantillon » non
# introduit, « origine » sans « géographique et sociale », qui est visé par l'article 1er, « directeur général »,
# autorisation préalable dans la frise, « date de publication », « c'est » sans antécédent ; conflit dès le 1er bloc.
MOBILIS = {
    "slug": "installation-enquete-mobilis", "date": "2026-11-25", "rubrique": "politique",
    "label": f"Régulation de l{AP}installation",
    "sous_titre": f"Le Sénat a voté *avant l{AP}enquête* qui vous interroge",
    "appel": f"Notre recommandation{NB}:", "voix_off": "femme_jeune", "badge": "Généralistes de ville",
    "bandeau": BANDEAU, "son_limite_db": -4.0,
    "blocs": [
        {"duree": 3.0, "texte": None, "fichier": "B0.mp4", "requete": "village street medical office facade daylight"},
        # p. 1, SITUATION : « L'Ordre et l'Irdes interrogent 20 443 généralistes sur leurs choix d'installation, alors
        # que le Sénat a déjà voté l'encadrement de l'installation en zone surdotée » ; généralistes en activité hors
        # établissement de santé, et remplaçants
        {"duree": 12.0, "fichier": "B1.mp4", "requete": "laptop email inbox hands desk",
         "texte": f"Généralistes de ville et remplaçants{NB}: | "
                  f"l{AP}Ordre et l{AP}Irdes interrogent *un échantillon*… | "
                  f"sur vos choix d{AP}installation, avec *l{AP}enquête Mobilis*. | "
                  f"Le Sénat a pourtant *déjà voté*… | "
                  f"d{AP}encadrer l{AP}installation en zone très dotée.",
         "voix": "[curious] Généralistes de ville et remplaçants : | l’Ordre et l’Irdès, un institut de recherche en "
                 "économie de la santé, interrogent un échantillon d’entre vous… | sur vos choix d’installation, avec "
                 "l’enquête Mobilis. | Le Sénat a pourtant déjà voté… | d’encadrer l’installation en zone très dotée.",
         "insert": {"type": "messagerie", "titre": "Votre messagerie", "messages": [
             {"de": "Ordre des médecins", "objet": "Enquête Mobilis, avec l’Irdes", "temps": 1}]}},
        # p. 1 : « l'enquête vise 20 443 médecins généralistes inscrits à l'Ordre » ; communiqué de l'Ordre (recherche
        # web) : « Les médecins seront sollicités par le Cnom via un envoi de courriels, du 23 novembre au 17 décembre »
        {"duree": 6.0, "type": "chiffre", "valeur": 20443, "suffixe": "",
         "legende": f"généralistes reçoivent l{AP}enquête par courriel, *jusqu{AP}au 17{NB}décembre*",
         "fichier": "B2.mp4", "requete": "smartphone notification on desk calm",
         "voix": "Vingt mille quatre cent quarante-trois généralistes la reçoivent par courriel, jusqu’au dix-sept "
                 "décembre, selon l’Ordre."},
        # p. 1 : « Elle porte sur l'origine géographique et sociale, la formation, ainsi que sur les lieux et les
        # pratiques au cours de la carrière »
        {"duree": 8.0, "fichier": "B3.mp4", "requete": "country road car driving countryside daylight",
         "texte": f"On vous demande votre *origine* géographique et sociale… | "
                  f"votre formation, vos lieux et vos pratiques *au fil des ans*.",
         "voix": "On vous demande votre origine, géographique et sociale… | votre formation, vos lieux et vos "
                 "pratiques, au fil de votre carrière.",
         "insert": {"type": "icones", "cartes": [
             {"icone": "repere", "label": "Origine", "temps": 0},
             {"icone": "compte_rendu", "label": "Formation", "temps": 1},
             {"icone": "horloge", "label": "Carrière", "temps": 1}]}},
        {"duree": 4.0, "type": "phrase", "fichier": "B4.mp4", "requete": "french flag government building daylight",
         "texte": f"Ce que le Sénat a voté, *le 11{NB}juin*{NB}:",
         "voix": "[matter-of-fact] Ce que le Sénat a voté, le onze juin :"},
        # Sénat, compte rendu du 11/06/2026 (scrutin n° 307 : 215 voix contre 118, « L'article 1er, modifié, est
        # adopté ») ; petite loi, art. L. 4131-8 CSP : installation d'un généraliste libéral ou recrutement par un centre
        # de santé d'un généraliste salarié dans une zone où « le niveau de l'offre de soins est particulièrement
        # élevé » « préalablement autorisé par le directeur général de l'agence régionale de santé, après avis du
        # conseil départemental de l'ordre des médecins » ; « L'autorisation est conditionnée à un engagement […] à
        # exercer, à temps partiel » en zone sous-dotée
        {"duree": 16.0, "fichier": "B5.mp4", "requete": "map with pins hands planning",
         "texte": f"L{AP}article 1er, contre *les déserts médicaux*. | "
                  f"Pour un généraliste libéral, ou salarié d{AP}un centre de santé… | "
                  f"*s{AP}installer* où l{AP}offre est particulièrement élevée… | "
                  f"demanderait une *autorisation de l{AP}ARS*, après avis de l{AP}Ordre. | "
                  f"Contre un engagement *à temps partiel* en zone sous-dotée.",
         "voix": "L’article premier de la proposition de loi contre les déserts médicaux. | Pour un généraliste "
                 "libéral, ou salarié d’un centre de santé… | s’installer là où l’offre de soins est particulièrement "
                 "élevée… | demanderait une autorisation préalable du directeur général de l’A.R.S., après avis du "
                 "conseil départemental de l’Ordre. | Elle serait accordée contre un engagement à exercer à temps "
                 "partiel en zone sous-dotée.",
         "insert": {"type": "frise", "etapes": [
             {"label": "Projet d’installation en zone très dotée", "temps": 2},
             {"label": "Avis de l’Ordre", "temps": 3},
             {"label": "Autorisation de l’ARS", "temps": 3},
             {"label": "Temps partiel en zone sous-dotée", "alerte": True, "temps": 4}]}},
        # Sénat, 11/06/2026 : « il ne sera pas possible d'achever l'examen de cette proposition de loi » ; dossier
        # législatif à jour du 01/12/2026 : aucune nouvelle séance ; p. 2, CE QUI POSE QUESTION : « Les résultats
        # arriveront-ils avant la loi ? […] Ni l'Ordre ni l'Irdes ne donnent de date de publication. »
        {"duree": 12.0, "fichier": "B6.mp4", "requete": "wall clock office daylight",
         "texte": f"Le texte n{AP}est *pas définitif*. | "
                  f"L{AP}examen s{AP}est arrêté *faute de temps*. | "
                  f"Les résultats de Mobilis arriveront-ils *avant la loi*{NB}? | "
                  f"Ni l{AP}Ordre ni l{AP}Irdes ne donnent *de date de publication*.",
         "voix": "Le texte n’est pas définitif. | L’examen s’est arrêté faute de temps, et peut reprendre à tout "
                 "moment. | [curious] Les résultats de Mobilis arriveront-ils avant la loi ? | Ni l’Ordre ni l’Irdès "
                 "ne donnent de date de publication.",
         "insert": {"type": "sablier", "pilules": [
             {"texte": f"Le texte{NB}: examen interrompu", "temps": 1},
             {"texte": f"Les résultats{NB}: quand{NB}?", "ton": "rouge", "temps": 2}]}},
        # LE REGARD DU CERCLE (attribué) : « Mobilis pose la question aux premiers intéressés : c'est l'outil qui
        # manquait, et il arrive après le vote. »
        {"duree": 7.0, "fichier": "B7.mp4", "requete": "doctor office door nameplate daylight",
         "texte": f"Selon nous, Mobilis est l{AP}outil *qui manquait*… | et il arrive *après le vote*.",
         "voix": "[warm] Selon nous, Mobilis est l’outil qui manquait… | et il arrive après le vote.",
         "insert": {"type": "duel", "cartes": [
             {"date": f"11{NB}juin", "texte": "Le Sénat vote l’article 1er", "temps": 0},
             {"date": "Novembre", "texte": "L’enquête vous interroge", "temps": 1}]}},
        # la promesse : la recommandation (répondre dès réception, surveiller les courriels indésirables) et les
        # demandes du Cercle (publication en entier, par territoire, dans un délai connu)
        {"duree": 8.0, "fichier": "B8.mp4", "requete": "notebook pen desk window light morning",
         "texte": f"Vous avez reçu *le courriel de l{AP}Ordre*{NB}? | "
                  f"Notre recommandation et *nos demandes* sont sur le site.",
         "voix": "[curious] Vous avez reçu le courriel de l’Ordre ? | Notre recommandation, et ce que nous demandons "
                 "pour les résultats, sont sur le site du Cercle.",
         "insert": {"type": "verrou", "n": 1}},
    ]}

# ------------------------------------------------------------------ 3. Téléconsultation (PDF p. 1 à 4)
# Relecture indépendante du 01/12 (8 erreurs, corrigées) : ouverture sans conflit pour le médecin traitant (le reel
# ouvre désormais sur le compte rendu), exceptions aux 3 jours coupées (« prescrit ou renouvelé », sage-femme
# référente, impossibilité « dûment justifiée par le patient », art. L. 6316-1 CSP), « il » ambigu, condition « pour
# une téléconsultation prise en charge » coupée, « le décret » sans antécédent, couverture à double sens. Propos de la
# ministre repris du compte rendu intégral du 18/11/2026 (« supprimés à ma demande »). Les fichiers de plans gardent
# leur numéro de recherche (« fichier ») : l'ordre des blocs a changé après la relecture.
TELECONSULTATION = {
    "slug": "teleconsultation-suivi-medecin-traitant", "date": "2026-11-25", "rubrique": "numerique",
    "label": "Téléconsultation",
    "sous_titre": f"Recevez-vous *le compte rendu* de téléconsultation{NB}?",
    "appel": f"Nos 2{NB}recommandations{NB}:", "voix_off": "femme_agee", "badge": "Médecins traitants",
    "bandeau": BANDEAU, "son_limite_db": -4.0,
    "blocs": [
        {"duree": 3.0, "texte": None, "fichier": "B0.mp4", "requete": "woman video call laptop home bright back view"},
        # p. 1 (Service-Public.fr, fiche Télésanté) : « Ce compte rendu est transmis à votre médecin traitant » ;
        # CE QUI POSE QUESTION : « Le compte rendu arrivera-t-il à chaque fois au médecin traitant ? »
        {"duree": 9.0, "fichier": "B3.mp4", "requete": "hands laptop video consultation desk bright",
         "texte": f"Médecins traitants{NB}: votre patient téléconsulte *ailleurs*… | "
                  f"le compte rendu doit *vous être transmis*. | "
                  f"Mais le recevez-vous *à chaque fois*{NB}?",
         "voix": "[curious] Médecins traitants : votre patient téléconsulte un autre médecin… | le compte rendu doit "
                 "vous être transmis. | Mais le recevez-vous à chaque fois ?",
         "insert": {"type": "appel", "etapes": [
             {"icone": "telephone", "label": "Téléconsultation", "note": "un autre médecin", "temps": 0},
             {"icone": "courrier", "label": "Compte rendu", "note": f"pour vous{NB}?", "temps": 1}]}},
        # p. 1, CE QUI EST CONFIRMÉ (Service-Public.fr) : « Le patient passe donc en principe par son médecin traitant.
        # Il peut s'en passer notamment s'il n'en a pas, si son médecin traitant n'est pas disponible dans un délai
        # compatible avec son état de santé, en cas d'urgence ou s'il a moins de 16 ans » ; compte rendu rédigé,
        # archivé, transmis au médecin traitant
        {"duree": 12.0, "fichier": "B4.mp4", "requete": "letter envelope mailbox hands",
         "texte": f"En principe, la téléconsultation passe *par vous*. | "
                  f"Votre patient peut s{AP}en passer… | "
                  f"notamment si vous n{AP}êtes *pas disponible à temps*. | "
                  f"Ce médecin rédige un compte rendu… et *vous le transmet*.",
         "voix": "En principe, la téléconsultation passe par le médecin traitant. | Votre patient peut s’en passer… | "
                 "notamment si vous n’êtes pas disponible dans un délai compatible avec son état de santé. | Le médecin "
                 "qui le reçoit rédige alors un compte rendu… et vous le transmet.",
         "insert": {"type": "choix", "lignes": [
             {"label": f"En principe{NB}: le médecin traitant", "ok": True, "temps": 0},
             {"label": f"Pas disponible à temps{NB}: un autre médecin", "ok": True, "temps": 2}]}},
        # HAS, référentiel des sociétés de téléconsultation (décembre 2023), critère 2.6.1 : « proposer à l'usager
        # d'indiquer et de transmettre au médecin salarié […] les coordonnées de son médecin traitant » ; seul critère
        # qui nomme le médecin traitant ; aucun ne porte sur la réception du compte rendu (vérifié le 01/12/2026)
        {"duree": 13.0, "fichier": "B8.mp4", "requete": "has-sante.fr referentiel teleconsultation",
         "texte": f"Dans le référentiel de la HAS pour les plateformes agréées… | "
                  f"un seul critère vous vise{NB}: | "
                  f"proposer au patient de donner *vos coordonnées*. | "
                  f"Rien sur *la réception* du compte rendu.",
         "voix": "Dans le référentiel de la H.A.S. pour les plateformes agréées par l’État… | un seul critère vous "
                 "vise : | proposer au patient de donner les coordonnées de son médecin traitant. | Rien ne porte sur la "
                 "réception du compte rendu.",
         "insert": {"type": "loupe", "site": "Référentiel de la HAS", "recherche": "réception du compte rendu",
                    "vide": "Aucun critère"}},
        # Sénat, compte rendu intégral des questions d'actualité du 18/11/2026 : « je suis résolument opposée à tous les
        # frais « coupe-file » que vous évoquez, et depuis le 1er octobre dernier, les frais facturés par certaines
        # plateformes de téléconsultation ont été supprimés à ma demande » ; p. 2 : téléconsultation du généraliste à
        # 25 € en métropole (Assurance Maladie), « une téléconsultation remboursée chez un généraliste se paie 25 € »
        {"duree": 12.0, "fichier": "B1.mp4", "requete": "smartphone payment card hands table",
         "texte": f"La ministre de la Santé est opposée *aux frais coupe-file*. | "
                  f"Certaines plateformes *les ont supprimés*… | "
                  f"depuis le 1er{NB}octobre, à sa demande. | "
                  f"Chez un généraliste, une téléconsultation remboursée… | "
                  f"coûte *25{NB}€* en métropole.",
         "voix": "[matter-of-fact] Au Sénat, la ministre de la Santé s’est dite opposée aux frais coupe-file. | Ceux de "
                 "certaines plateformes ont été supprimés… | depuis le premier octobre, à sa demande. | Chez un "
                 "généraliste, une téléconsultation remboursée… | coûte vingt-cinq euros, en métropole.",
         "insert": {"type": "ticket", "titre": "Téléconsultation remboursée", "lignes": [
             {"label": "Frais de certaines plateformes", "valeur": "supprimés", "ok": False, "temps": 1},
             {"label": "Généraliste, en métropole", "valeur": f"25{NB}€", "ok": True, "temps": 4}]}},
        # p. 2 : III de l'article D. 4081-6 du code de la santé publique (décret n° 2024-164) : pour une téléconsultation
        # prise en charge, pas « d'autres montants que ceux fixés par les tarifs conventionnels » ; « Seules des
        # prestations optionnelles, annoncées comme telles, peuvent s'y ajouter » ; CE QUI POSE QUESTION : « Le décret en
        # admet sans les définir. […] Cette liste n'a pas été publiée. »
        {"duree": 13.0, "fichier": "B2.mp4", "requete": "invoice paper pen desk close up",
         "texte": f"Pour une téléconsultation remboursée{NB}: | "
                  f"rien *au-delà du tarif*… | "
                  f"sauf des *options*, annoncées comme telles. | "
                  f"Lesquelles{NB}? Le texte *ne les définit pas*. | "
                  f"Et *aucune liste* n{AP}a été publiée.",
         "voix": "Pour une téléconsultation remboursée, | une plateforme agréée ne peut rien demander au-delà du tarif "
                 "conventionnel… | sauf des prestations optionnelles, annoncées comme telles. | [curious] Lesquelles ? "
                 "Le texte ne les définit pas. | Et aucune liste n’a été publiée.",
         "insert": {"type": "choix", "lignes": [
             {"label": "Le tarif conventionnel", "ok": True, "temps": 1},
             {"label": "Options annoncées comme telles", "ok": True, "temps": 2},
             {"label": f"Lesquelles{NB}?", "temps": 3}]}},
        # art. L. 6316-1 du code de la santé publique (Service-Public.fr, recherche web) : pas plus de trois jours, ni
        # de renouvellement au-delà ; dérogation si l'arrêt est « prescrit ou renouvelé par le médecin traitant ou la
        # sage-femme référente » ou en cas d'impossibilité, « dûment justifiée par le patient », de consulter en
        # présence d'un professionnel pour obtenir la prolongation ; p. 2, IMPACT : « Toute prolongation d'arrêt au-delà
        # de 3 jours revient au médecin traitant, ou à un médecin qui voit le patient au cabinet »
        {"duree": 15.0, "fichier": "B5.mp4", "requete": "calendar desk pen planning daylight",
         "texte": f"En téléconsultation, un arrêt de travail ne peut pas dépasser *3{NB}jours*… | "
                  f"sauf s{AP}il est prescrit ou renouvelé *par le médecin traitant*… | "
                  f"ou si le patient *justifie* ne pas pouvoir consulter en présentiel. | "
                  f"Au-delà, la prolongation revient *au médecin traitant*… | "
                  f"ou à un médecin qui voit le patient *au cabinet*.",
         "voix": "En téléconsultation, un arrêt de travail ne peut pas dépasser trois jours, renouvellement compris… | "
                 "sauf s’il est prescrit ou renouvelé par le médecin traitant, ou la sage-femme référente… | ou si le "
                 "patient justifie qu’il ne peut pas consulter en présentiel pour le prolonger. | Au-delà, la "
                 "prolongation revient au médecin traitant… | ou à un médecin qui voit le patient au cabinet.",
         "insert": {"type": "ordonnance", "titre": "Arrêt de travail", "marque": "Téléconsultation", "lignes": [
             {"label": f"3{NB}jours au plus", "note": "renouvellement compris", "temps": 0},
             {"label": "Sauf médecin traitant", "note": "ou sage-femme référente", "temps": 1}],
             "pied": f"Au-delà{NB}: traitant ou cabinet", "temps_pied": 3}},
        # LE REGARD DU CERCLE (attribué) : « Bien utilisée, la téléconsultation agréée n'est pas une concurrente du
        # médecin traitant : c'est son relais. »
        {"duree": 8.0, "fichier": "B6.mp4", "requete": "doctor desk phone call daylight hands",
         "texte": f"Selon nous, la téléconsultation agréée… | "
                  f"bien utilisée, n{AP}est pas *votre concurrente*… | "
                  f"c{AP}est *votre relais*.",
         "voix": "[warm] Selon nous, la téléconsultation agréée… | bien utilisée, n’est pas votre concurrente… | c’est "
                 "votre relais.",
         "insert": {"type": "circuit", "lignes": [
             {"titre": "Agenda plein", "etapes": ["Téléconsultation agréée", "Compte rendu"],
              "fin": "votre relais", "ok": True}]}},
        # la promesse : les 2 recommandations (médecin traitant ; généraliste qui veut téléconsulter)
        {"duree": 7.0, "fichier": "B7.mp4", "requete": "notebook pen desk window light morning",
         "texte": f"Comment utiliser la téléconsultation *sans perdre le suivi*{NB}? | "
                  f"Nos *2{NB}recommandations* sont sur le site.",
         "voix": "[curious] Comment utiliser la téléconsultation sans perdre le suivi de vos patients ? | Nos deux "
                 "recommandations sont sur le site du Cercle.",
         "insert": {"type": "verrou", "n": 2}},
    ]}

# caractères lus par seconde, mesurés le 05/11/2026 sur les rendus (fin de reel comprise)
CARS_PAR_SECONDE = {"homme_age": 14.1, "femme_agee": 15.8, "femme_jeune": 14.6}
for ep in (CHOLESTEROL, MOBILIS, TELECONSULTATION):
    d = EP / f"{ep['date']}-{ep['slug']}"
    (d / "broll").mkdir(parents=True, exist_ok=True)
    (d / "script.json").write_text(json.dumps(ep, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lu = re.sub(r"\[[a-z-]+\]\s*", "", " ".join((b.get("voix") or "") for b in ep["blocs"])).replace(" | ", " ")
    s = len(lu) / CARS_PAR_SECONDE[ep["voix_off"]] + len(ep["blocs"]) - 1
    print(f"{d.name} : {len(ep['blocs']) - 1} plans, {len(lu)} caractères lus, environ {s // 60:.0f} min {s % 60:02.0f} s, "
          f"environ {len(lu) * 300 / 1400:.0f} crédits")
