# -*- coding: utf-8 -*-
"""
Code unique des activités réglementées (Artisanat, Tourisme, Sport & Cinéma) minimal (V2.2 — 56 articles, 5 Livres).
Remplace les 5 019 articles (641 719 mots) des Codes de l'artisanat (392), du tourisme (641),
du sport (1 905) et du cinéma et de l'image animée (2 057).
100 % compatible avec le socle UE (2006/123 Services, 2005/36 Qualifications, 2018/958 Proportionnalité,
2015/2302 Voyages à forfait, 2018/1808 SMA) et 100 % adoptable par simple loi ordinaire
(Art. 4, 8, 11, 14, 16, 17 DDHC ; PFRLR liberté d'association ; Art. 34 & 72 Const.).
"""
from __future__ import annotations

ARTICLES: list[dict] = [
    # =========================================================================
    # LIVRE I — LIBERTÉ D'ENTREPRENDRE, SERVICES ET ARTISANAT (1-12)
    # =========================================================================
    {
        "num": 1,
        "livre": "Livre I — Liberté d'entreprendre, services et artisanat",
        "titre": "Principe constitutionnel de liberté d'entreprendre et d'exercice",
        "nature": "Constitution + UE",
        "base": "Art. 4 DDHC ; Art. 9 & 16 dir. 2006/123/CE (Services)",
        "texte": (
            "L'accès à toute activité artisanale, touristique, sportive, culturelle ou de services et son exercice sont libres, "
            "conformément à l'article 4 de la Déclaration des droits de l'homme et du citoyen et à la directive 2006/123/CE relative aux services dans le marché intérieur. "
            "Aucune autorisation préalable, licence, agrément ou condition de diplôme ne peut être exigé sauf raison impérieuse d'intérêt général "
            "liée à la sécurité physique ou à la santé publique, strictement nécessaire et proportionnée."
        ),
    },
    {
        "num": 2,
        "livre": "Livre I — Liberté d'entreprendre, services et artisanat",
        "titre": "Interdiction des tests de besoins économiques et des numerus clausus",
        "nature": "UE",
        "base": "Art. 14 & 15 dir. 2006/123/CE",
        "texte": (
            "Conformément aux articles 14 et 15 de la directive 2006/123/CE, sont interdits et abrogés toute exigence subordonnant l'ouverture d'une activité "
            "à la preuve de l'existence d'un besoin économique ou d'une demande du marché, toute intervention directe ou indirecte de concurrents dans la délivrance d'une autorisation, "
            "tout quota territorial, ainsi que tout tarif minimal ou maximal obligatoire."
        ),
    },
    {
        "num": 3,
        "livre": "Livre I — Liberté d'entreprendre, services et artisanat",
        "titre": "Guichet unique électronique et silence vaut accord",
        "nature": "UE",
        "base": "Art. 6 & 13 § 4 dir. 2006/123/CE",
        "texte": (
            "Toutes les formalités relatives à l'accès à une activité de services s'effectuent à distance et par voie électronique via un guichet unique gratuit. "
            "Dans les rares cas où une autorisation demeure requise par la loi pour des motifs de sécurité physique, le délai d'instruction ne peut excéder trente jours ; "
            "à défaut de réponse dans ce délai, l'autorisation est réputée octroyée."
        ),
    },
    {
        "num": 4,
        "livre": "Livre I — Liberté d'entreprendre, services et artisanat",
        "titre": "Libre prestation de services transfrontalière",
        "nature": "UE",
        "base": "Art. 16 dir. 2006/123/CE ; Art. 5 dir. 2005/36/CE",
        "texte": (
            "Tout prestataire légalement établi dans un autre État membre de l'Union européenne ou de l'Espace économique européen peut librement fournir ses services en France "
            "de manière temporaire ou occasionnelle, sans obligation d'établissement local, d'immatriculation supplémentaire ni d'autorisation préalable, "
            "conformément à l'article 16 de la directive 2006/123/CE et à l'article 5 de la directive 2005/36/CE."
        ),
    },
    {
        "num": 5,
        "livre": "Livre I — Liberté d'entreprendre, services et artisanat",
        "titre": "Reconnaissance mutuelle des qualifications professionnelles",
        "nature": "UE",
        "base": "Art. 10 à 14 dir. 2005/36/CE",
        "texte": (
            "Lorsqu'une qualification professionnelle demeure légalement exigée pour une activité présentant un risque grave pour la sécurité physique ou la santé, "
            "toute attestation de compétence, carte professionnelle européenne ou titre de formation délivré par un autre État membre est reconnu selon le régime général de la directive 2005/36/CE. "
            "L'autorité compétente accuse réception dans le mois et statue dans un délai maximal de trois mois, porté à quatre mois dans les cas complexes. "
            "En cas de différence substantielle prouvée, le demandeur choisit librement entre un stage d'adaptation et une épreuve d'aptitude."
        ),
    },
    {
        "num": 6,
        "livre": "Livre I — Liberté d'entreprendre, services et artisanat",
        "titre": "Contrôle de proportionnalité obligatoire avant toute nouvelle réglementation",
        "nature": "UE",
        "base": "Art. 4 & 7 dir. (UE) 2018/958",
        "texte": (
            "Conformément à la directive (UE) 2018/958, tout projet de texte législatif ou réglementaire restreignant l'accès à une profession ou son exercice "
            "fait l'objet d'une évaluation préalable et publique de proportionnalité démontrant objectivement que l'objectif de sécurité ou de santé publique "
            "ne peut être atteint par des moyens moins restrictifs."
        ),
    },
    {
        "num": 7,
        "livre": "Livre I — Liberté d'entreprendre, services et artisanat",
        "titre": "Liberté des communications commerciales et de la publicité",
        "nature": "UE",
        "base": "Art. 24 dir. 2006/123/CE",
        "texte": (
            "Toutes les interdictions totales de communication commerciale ou de publicité pour les professions artisanales, touristiques, sportives ou culturelles sont supprimées, "
            "sous réserve de la loyauté et de la véracité des informations diffusées conformément au Code de la consommation."
        ),
    },
    {
        "num": 8,
        "livre": "Livre I — Liberté d'entreprendre, services et artisanat",
        "titre": "Libéralisation des métiers de l'artisanat",
        "nature": "Souplesse libérale",
        "base": "Abrogation des qualifications obligatoires sans risque grave (ex-loi 1996 / Code artisanat)",
        "texte": (
            "L'exercice des métiers de l'artisanat — notamment coiffure, soins esthétiques, boulangerie, pâtisserie, boucherie, cordonnerie, mécanique légère et entretien courant — est libre sans condition de diplôme préalable, "
            "dans le respect des règles sanitaires européennes et du droit commun de la responsabilité. "
            "Seuls les travaux comportant un risque grave pour la sécurité des personnes (installations électriques et gaz, gros œuvre structurel, organes de sécurité automobile) "
            "requièrent une qualification ou une expérience professionnelle attestée de trois ans."
        ),
    },
    {
        "num": 9,
        "livre": "Livre I — Liberté d'entreprendre, services et artisanat",
        "titre": "Fin de l'adhésion et des cotisations obligatoires aux Chambres de métiers (CMA)",
        "nature": "Constitution + Souplesse",
        "base": "Art. 14 DDHC & Art. 34 Const. ; Liberté d'association",
        "texte": (
            "L'affiliation obligatoire aux Chambres de métiers et de l'artisanat (CMA) ainsi que la taxe additionnelle pour frais de chambre sont abrogées. "
            "Les chambres de métiers se transforment en organismes privés de services financés librement par les cotisations volontaires de leurs adhérents et la vente de prestations concurrentielles. Chaque chambre est transformée, à l'entrée en vigueur du présent code, en une association régie par la loi du 1er juillet 1901 relative au contrat d'association, constituée par les artisans qui y adhèrent, qui lui succède dans ses biens, droits et obligations, à l'exception des biens affectés à une mission de service public, transférés à l'État."
        ),
    },
    {
        "num": 10,
        "livre": "Livre I — Liberté d'entreprendre, services et artisanat",
        "titre": "Registre unique des entreprises et liberté des appellations artisanales",
        "nature": "Souplesse libérale",
        "base": "Fin du Répertoire des métiers séparé et des titres administratifs rigides",
        "texte": (
            "Le Répertoire des métiers distinct est supprimé au profit du seul Registre national des entreprises numérique. "
            "Tout professionnel peut librement utiliser la mention d'artisan ou de fabrication artisanale dès lors que cette présentation n'induit pas le consommateur en erreur "
            "sur le caractère effectif de son savoir-faire."
        ),
    },
    {
        "num": 11,
        "livre": "Livre I — Liberté d'entreprendre, services et artisanat",
        "titre": "Information transparente des destinataires de services",
        "nature": "UE",
        "base": "Art. 22 dir. 2006/123/CE",
        "texte": (
            "Tout prestataire met à la disposition du client, de manière claire et avant la conclusion du contrat, son identité, ses coordonnées, "
            "son prix ou sa méthode de calcul, ses conditions générales ainsi que, lorsqu'elle existe, son assurance de responsabilité professionnelle."
        ),
    },
    {
        "num": 12,
        "livre": "Livre I — Liberté d'entreprendre, services et artisanat",
        "titre": "Interdiction des discriminations liées à la nationalité ou à la résidence",
        "nature": "UE",
        "base": "Art. 20 dir. 2006/123/CE",
        "texte": (
            "Les conditions générales d'accès à un service ne peuvent comporter de conditions discriminatoires fondées sur la nationalité ou le lieu de résidence du destinataire, "
            "à moins que ces différences ne soient directement justifiées par des critères objectifs."
        ),
    },

    # =========================================================================
    # LIVRE II — TOURISME, HÉBERGEMENT ET VOYAGES À FORFAIT (13-23)
    # =========================================================================
    {
        "num": 13,
        "livre": "Livre II — Tourisme, hébergement et voyages à forfait",
        "titre": "Liberté des activités touristiques et suppression d'Atout France",
        "nature": "Souplesse libérale",
        "base": "Fin de l'immatriculation obligatoire et du classement hôtelier étatique",
        "texte": (
            (
                "L'exploitation d'hôtels, campings, résidences de tourisme, agences de voyages, plateformes de réservation et activités de guidage est libre. "
                "L'immatriculation administrative obligatoire auprès d'Atout France, le classement officiel par étoiles géré par l'État et la carte professionnelle obligatoire de guide-conférencier sont abrogés au profit des labels privés volontaires et de la transparence des avis clients. "
                "Atout France est dissous."
            )
        ),
    },
    {
        "num": 14,
        "livre": "Livre II — Tourisme, hébergement et voyages à forfait",
        "titre": "Voyages à forfait : information précontractuelle normalisée UE",
        "nature": "UE",
        "base": "Art. 3 & 5 dir. (UE) 2015/2302",
        "texte": (
            "Conformément à la directive (UE) 2015/2302, avant que le voyageur ne soit lié par un contrat de voyage à forfait (combinaison d'au moins deux services de voyage pour le même voyage), "
            "l'organisateur ou le détaillant lui fournit gratuitement le formulaire d'information standard de l'Union européenne ainsi que les caractéristiques principales, "
            "le prix total taxes comprises et les conditions de résiliation."
        ),
    },
    {
        "num": 15,
        "livre": "Livre II — Tourisme, hébergement et voyages à forfait",
        "titre": "Voyages à forfait : exécution, modification et résiliation",
        "nature": "UE",
        "base": "Art. 11, 12 & 13 dir. (UE) 2015/2302",
        "texte": (
            "L'organisateur est responsable de la bonne exécution de tous les services de voyage compris dans le forfait ; toute non-conformité ouvre droit à remédiation, réduction de prix appropriée et réparation du préjudice conformément à l'article 14 de la directive (UE) 2015/2302. "
            "Le voyageur peut céder son contrat à un autre voyageur remplissant les conditions applicables et résilier sans frais si le prix est majoré de plus de 8 %. "
            "Il peut également résilier le contrat avant le début du forfait sans frais de résiliation si des circonstances exceptionnelles et inévitables survenant au lieu de destination "
            "ont des conséquences importantes sur l'exécution du forfait, et obtenir le remboursement intégral dans les quatorze jours. "
            "En cours de voyage, l'organisateur prête assistance au voyageur en difficulté et supporte les coûts d'hébergement pour trois nuitées au plus lorsque le retour est rendu impossible par des circonstances exceptionnelles et inévitables."
        ),
    },
    {
        "num": 16,
        "livre": "Livre II — Tourisme, hébergement et voyages à forfait",
        "titre": "Protection contre l'insolvabilité librement assurée dans l'UE",
        "nature": "UE + Souplesse",
        "base": "Art. 17, 18 & 19 dir. (UE) 2015/2302 ; Fin du monopole de fait APST",
        "texte": (
            (
                "Tout organisateur de voyages à forfait et tout professionnel facilitant des prestations de voyage liées souscrit une garantie financière effective contre l'insolvabilité couvrant le remboursement des paiements effectués et, si le transport est inclus, le rapatriement des voyageurs, conformément à l'article 17 de la directive (UE) 2015/2302. "
                "Cette garantie est librement souscrite auprès de tout assureur, établissement de crédit ou fonds de garantie agréé dans l'Union européenne. "
                "Toute protection contre l'insolvabilité constituée par un organisateur conformément au droit de son État membre d'établissement est reconnue de plein droit en France. "
                "Un point de contact central, désigné par décret, assure la coopération administrative transfrontalière et répond aux demandes des autres États membres dans les délais fixés à l'article 18 de la directive (UE) 2015/2302. "
                "L'autorité mentionnée à l'article 66 du Code de la consommation minimal contrôle l'application des articles 14 à 16, dont les manquements sont punis des amendes prévues à l'article 68 du Code de la consommation minimal. Le fait d'organiser des voyages à forfait sans la garantie prévue au présent article est puni d'un an d'emprisonnement et de 15 000 euros d'amende."
            )
        ),
    },
    {
        "num": 17,
        "livre": "Livre II — Tourisme, hébergement et voyages à forfait",
        "titre": "Liberté de la location touristique de courte durée",
        "nature": "Constitution + Souplesse",
        "base": "Art. 2 & 17 DDHC (droit de propriété) ; Art. 72 Const. ; Fin de la loi Le Meur",
        "texte": (
            "Tout propriétaire dispose librement de son bien pour le louer en meublé de tourisme sans autorisation préalable de changement d'usage, sans obligation de compensation "
            "et sans plafond national arbitraire de nuitées, dans le seul respect du règlement de copropriété librement stipulé et des normes de sécurité incendie. "
            "La déclaration en mairie se limite à une transmission électronique unique et gratuite conforme au règlement (UE) 2024/1028 relatif à la collecte de données sur les locations de courte durée."
        ),
    },
    {
        "num": 18,
        "livre": "Livre II — Tourisme, hébergement et voyages à forfait",
        "titre": "Suppression des licences administratives de débits de boissons (Licences III/IV)",
        "nature": "Souplesse libérale",
        "base": "Fin des quotas et licences payantes ; Maintien de la protection des mineurs",
        "texte": (
            "Le régime des licences administratives contingentées de débits de boissons (licences III et IV) et les quotas communaux par habitant sont abrogés. "
            "Tout établissement de restauration ou de débit de boissons ouvre librement après simple déclaration électronique au maire, "
            "dans le strict respect de l'interdiction absolue de vente d'alcool aux mineurs et des règles d'ordre public contre les nuisances sonores."
        ),
    },
    {
        "num": 19,
        "livre": "Livre II — Tourisme, hébergement et voyages à forfait",
        "titre": "Liberté des horaires d'ouverture et des tarifs touristiques",
        "nature": "Souplesse libérale",
        "base": "Art. 4 DDHC ; Liberté commerciale",
        "texte": (
            "Les établissements hôteliers, restaurants, commerces situés en zone touristique et prestataires de loisirs fixent librement leurs tarifs et leurs horaires d'ouverture, "
            "y compris le dimanche et en soirée, dans le respect des règles de voisinage."
        ),
    },
    {
        "num": 20,
        "livre": "Livre II — Tourisme, hébergement et voyages à forfait",
        "titre": "Chèques-vacances : fin du monopole de l'ANCV",
        "nature": "Souplesse libérale",
        "base": "Ouverture à la concurrence des titres-vacances",
        "texte": (
            (
                "Le monopole légal de l'Agence nationale pour les chèques-vacances (ANCV) est abrogé. "
                "Tout émetteur privé ou établissement de paiement agréé peut émettre des titres-vacances dématérialisés librement négociés avec les employeurs et les prestataires. "
                "L'Agence nationale pour les chèques-vacances est dissoute ; "
                "les titres qu'elle a émis demeurent valables et remboursables jusqu'à leur échéance."
            )
        ),
    },
    {
        "num": 21,
        "livre": "Livre II — Tourisme, hébergement et voyages à forfait",
        "titre": "Taxe de séjour facultative et transparente",
        "nature": "Constitution",
        "base": "Art. 72 Constitution ; Art. 14 DDHC",
        "texte": (
            "Les communes peuvent instituer par délibération publique une taxe de séjour plafonnée par la loi de finances ; "
            "son produit et son affectation sont publiés annuellement en données ouvertes. Les offices de tourisme obligatoires sont supprimés."
        ),
    },
    {
        "num": 22,
        "livre": "Livre II — Tourisme, hébergement et voyages à forfait",
        "titre": "Application directe du règlement européen sur les données de location courte durée",
        "nature": "UE",
        "base": "Règlement (UE) 2024/1028",
        "texte": (
            "La collecte et le partage de données relatives aux services de location de logements de courte durée via les plateformes en ligne "
            "sont directement régis par le règlement (UE) 2024/1028, sans obligation déclarative locale supplémentaire."
        ),
    },
    {
        "num": 23,
        "livre": "Livre II — Tourisme, hébergement et voyages à forfait",
        "titre": "Liberté des remontées mécaniques et domaines skiables",
        "nature": "Constitution + Souplesse",
        "base": "Art. 72 Constitution ; Fin du régime dérogatoire loi Montagne",
        "texte": (
            (
                "Les collectivités territoriales gèrent librement les remontées mécaniques et domaines skiables en régie, par concession ou en propriété privée, selon le seul droit commun du Code de la commande publique et des règles de sécurité des équipements. "
                "Les servitudes instituées en application des articles L. "
                "342-20 et suivants du code du tourisme antérieur demeurent régies par ces dispositions, qui restent applicables à l'institution de nouvelles servitudes, contre juste indemnité."
            )
        ),
    },

    # =========================================================================
    # LIVRE III — SPORT LIBRE, CONCURRENCE DES LIGUES ET SÉCURITÉ (24-34)
    # =========================================================================
    {
        "num": 24,
        "livre": "Livre III — Sport libre, concurrence des ligues et sécurité",
        "titre": "Liberté d'organisation sportive et fin du monopole fédéral unique",
        "nature": "Constitution + UE",
        "base": "PFRLR Liberté d'association (CC 71-44 DC) ; CJUE Superleague (C-333/21) & ISU",
        "texte": (
            "Toute personne, association ou société sportive peut librement organiser des compétitions, championnats, ligues professionnelles ou fédérations sportives, "
            "sans autorisation préalable d'une fédération concurrente ni monopole légal de délégation ministérielle. "
            "Conformément au droit européen de la concurrence, aucune fédération ne peut sanctionner un athlète ou un club pour sa participation à une compétition indépendante."
        ),
    },
    {
        "num": 25,
        "livre": "Livre III — Sport libre, concurrence des ligues et sécurité",
        "titre": "Propriété des droits d'exploitation audiovisuelle et commerciale",
        "nature": "Constitution + Souplesse",
        "base": "Art. 2 & 17 DDHC ; Fin de la mutualisation forcée par décret",
        "texte": (
            "Les clubs et organisateurs de manifestations sportives sont librement propriétaires des droits d'exploitation audiovisuelle, commerciale et numérique de leurs compétitions. "
            "Ils peuvent les commercialiser individuellement ou les mutualiser volontairement au sein d'une ligue par contrat librement négocié, sans prélèvement obligatoire ni intervention ministérielle. "
            "En cas d'atteinte grave et répétée à ces droits par un service de communication au public en ligne diffusant illicitement une compétition ou manifestation sportive en direct, "
            "le titulaire des droits d'exploitation audiovisuelle peut saisir le président du tribunal judiciaire, statuant selon la procédure accélérée au fond ou en référé, "
            "afin d'ordonner toutes mesures proportionnées de blocage, de retrait ou de déréférencement, y compris dynamiques pour la durée de la compétition, "
            "à l'encontre de toute personne susceptible de contribuer à y remédier, notamment les fournisseurs d'accès à internet et moteurs de recherche."
        ),
    },
    {
        "num": 26,
        "livre": "Livre III — Sport libre, concurrence des ligues et sécurité",
        "titre": "Liberté des statuts des clubs et sociétés sportives",
        "nature": "Souplesse libérale",
        "base": "Droit commun des sociétés ; Suppression des statuts sportifs dérogatoires",
        "texte": (
            "Les clubs sportifs professionnels adoptent librement toute forme sociale du Code de commerce (SAS, SA, SARL) ou associative, "
            "sans obligation de maintenir une association support séparée ni plafonnement réglementaire des investissements ou rémunérations."
        ),
    },
    {
        "num": 27,
        "livre": "Livre III — Sport libre, concurrence des ligues et sécurité",
        "titre": "Libéralisation de l'enseignement sportif et maintien des seules activités à haut risque",
        "nature": "UE + Souplesse",
        "base": "Art. 5 dir. 2005/36/CE ; Dir. 2018/958 ; Fin du monopole BPJEPS/DEJEPS hors haut risque",
        "texte": (
            (
                (
                    "L'enseignement, l'animation et l'encadrement rémunérés des activités physiques et sportives (notamment remise en forme, coaching, fitness, sports collectifs, tennis, danse, natation surveillée) sont libres sans obligation de diplôme d'État. "
                    "Seul l'encadrement des activités à environnement spécifique comportant un risque grave pour la vie humaine, dont la liste limitative est la suivante : "
                    "alpinisme, plongée subaquatique, parachutisme, spéléologie, ski hors-piste et vol libre, requiert une qualification de sécurité reconnue, les titres délivrés dans tout État membre de l'Union européenne étant admis de plein droit conformément à l'article 5. "
                    "Nul ne peut, à titre rémunéré ou bénévole, enseigner, animer ou encadrer une activité physique ou sportive s'il a été condamné pour crime ou pour un délit sexuel, de violences ou de trafic de stupéfiants. "
                    "Pour l'encadrement de mineurs, l'employeur ou l'association obtient de l'administration la vérification du bulletin n° 2 du casier judiciaire et du FIJAIS. "
                    "Le préfet interdit d'exercer, après procédure contradictoire sauf urgence, toute personne dont l'activité met en danger les pratiquants. "
                    "Le fait d'exercer malgré cette incapacité ou cette interdiction, ou de ne pas faire procéder à cette vérification, est puni d'un an d'emprisonnement et de 15 000 euros d'amende."
                )
            )
        ),
    },
    {
        "num": 28,
        "livre": "Livre III — Sport libre, concurrence des ligues et sécurité",
        "titre": "Suppression du certificat médical obligatoire",
        "nature": "Souplesse libérale",
        "base": "Responsabilité individuelle ; Fin de la paperasse médicale",
        "texte": (
            "L'obligation légale de présenter un certificat médical de non-contre-indication pour la prise d'une licence sportive ou la participation à une compétition est abrogée. "
            "Chaque pratiquant majeur ou représentant légal d'un mineur apprécie librement son aptitude médicale, les organisateurs pouvant proposer un questionnaire de santé volontaire."
        ),
    },
    {
        "num": 29,
        "livre": "Livre III — Sport libre, concurrence des ligues et sécurité",
        "titre": "Sécurité des équipements et assurance obligatoire",
        "nature": "Souplesse libérale",
        "base": "Droit commun ERP & responsabilité civile",
        "texte": (
            "Les établissements et enceintes sportives sont soumis au seul droit commun de la sécurité incendie et de l'hygiène des établissements recevant du public. Les associations, sociétés et fédérations sportives, les organisateurs de manifestations ouvertes aux licenciés et les exploitants d'établissements d'activités physiques et sportives assurent leur responsabilité civile, celle de leurs préposés et celle des pratiquants. Les organisateurs informent les participants de leurs garanties. Demeurent en vigueur les articles L. 321-1 à L. 321-9 et L. 331-9 à L. 331-12 du code du sport antérieur."
        ),
    },
    {
        "num": 30,
        "livre": "Livre III — Sport libre, concurrence des ligues et sécurité",
        "titre": "Lutte contre le dopage alignée sur le Code mondial antidopage",
        "nature": "International + Constitution",
        "base": "Convention UNESCO contre le dopage ; Art. 16 DDHC (droits de la défense)",
        "texte": (
            "L'Agence française de lutte contre le dopage (AFLD) exerce ses missions de contrôle et de sanction dans le strict périmètre de la Convention internationale contre le dopage dans le sport "
            "et du Code mondial antidopage. Elle peut prononcer, selon la gravité et la récidive des manquements, l'avertissement, l'annulation des résultats, "
            "la suspension de participation aux compétitions et manifestations sportives dans les plafonds du Code mondial antidopage et, le cas échéant, la publication de la décision, "
            "dans le respect du principe du contradictoire, de la proportionnalité des peines et du droit au recours juridictionnel effectif garanti par l'article 16 de la Déclaration des droits de l'homme et du citoyen."
        ),
    },
    {
        "num": 31,
        "livre": "Livre III — Sport libre, concurrence des ligues et sécurité",
        "titre": "Agents sportifs : fin de la licence monopolistique",
        "nature": "UE + Souplesse",
        "base": "Art. 16 dir. 2006/123/CE ; Liberté contractuelle",
        "texte": (
            "L'activité de mise en relation et de représentation d'athlètes ou de clubs s'exerce librement sans examen ni licence fédérale préalable, "
            "dans le respect de la transparence contractuelle des honoraires et de la prévention des conflits d'intérêts."
        ),
    },
    {
        "num": 32,
        "livre": "Livre III — Sport libre, concurrence des ligues et sécurité",
        "titre": "Sûreté des manifestations sportives",
        "nature": "Constitution",
        "base": "Art. 12 & 16 DDHC ; Ordre public",
        "texte": (
            (
                "Les organisateurs de manifestations sportives assurent le service d'ordre privé à l'intérieur des enceintes. "
                "Seule l'autorité judiciaire peut prononcer, à titre de peine complémentaire pour une infraction commise dans une enceinte sportive ou à ses abords, une interdiction de stade d'une durée maximale de cinq ans ; "
                "toute mesure administrative conservatoire d'urgence prise par le préfet, par arrêté motivé, pour prévenir un trouble grave à l'ordre public ne peut excéder la durée de la manifestation ou un mois et est soumise au contrôle immédiat du juge des référés. "
                "La violation de ces interdictions est punie d'un an d'emprisonnement et de 3 750 euros d'amende."
            )
        ),
    },
    {
        "num": 33,
        "livre": "Livre III — Sport libre, concurrence des ligues et sécurité",
        "titre": "Fin de la taxe Buffet et de l'Agence nationale du sport (ANS)",
        "nature": "Constitution + Souplesse",
        "base": "Art. 14 DDHC & Art. 34 Const.",
        "texte": (
            (
                "La taxe affectée sur la cession des droits de diffusion audiovisuelle des manifestations sportives (taxe Buffet) est abrogée. "
                "Tout soutien public au sport de haut niveau ou aux équipements relève exclusivement de crédits transparents votés en loi de finances ou par les collectivités locales. "
                "L'Agence nationale du sport est dissoute."
            )
        ),
    },
    {
        "num": 34,
        "livre": "Livre III — Sport libre, concurrence des ligues et sécurité",
        "titre": "Sélection des équipes nationales",
        "nature": "Souplesse libérale",
        "base": "Reconnaissance CIO / fédérations internationales",
        "texte": (
            "Les fédérations affiliées aux fédérations internationales reconnues par le Comité international olympique organisent librement la sélection des équipes représentant la France "
            "aux compétitions olympiques et internationales, selon des critères objectifs et publics."
        ),
    },

    # =========================================================================
    # LIVRE IV — CINÉMA, AUDIOVISUEL ET LIBERTÉ DE CRÉATION (35-44)
    # =========================================================================
    {
        "num": 35,
        "livre": "Livre IV — Cinéma, audiovisuel et liberté de création",
        "titre": "Liberté de création, de production et de diffusion cinématographique",
        "nature": "Constitution",
        "base": "Art. 11 DDHC (liberté d'expression et de création)",
        "texte": (
            "La création, la production, la distribution et l'exploitation d'œuvres cinématographiques et audiovisuelles sont libres, "
            "conformément à l'article 11 de la Déclaration des droits de l'homme et du citoyen. "
            "Aucune autorisation préalable d'exercice ni agrément administratif de production ou de distribution n'est requis."
        ),
    },
    {
        "num": 36,
        "livre": "Livre IV — Cinéma, audiovisuel et liberté de création",
        "titre": "Abrogation de la chronologie des médias",
        "nature": "Souplesse libérale",
        "base": "Liberté contractuelle ; Aucune obligation UE de chronologie",
        "texte": (
            "La chronologie légale et réglementaire des médias est intégralement abrogée. "
            "Les producteurs, distributeurs, exploitants de salles de cinéma, éditeurs de services de télévision et plateformes de vidéo à la demande "
            "fixent librement par contrat les dates, supports et exclusivités d'exploitation de chaque œuvre."
        ),
    },
    {
        "num": 37,
        "livre": "Livre IV — Cinéma, audiovisuel et liberté de création",
        "titre": "Suppression des taxes affectées CNC et des quotas de financement forcés",
        "nature": "Constitution + Souplesse",
        "base": "Art. 14 DDHC & Art. 34 Const. ; Suppression TSA, taxes TV/VOD et obligations 20-25 %",
        "texte": (
            "Sont abrogées la taxe spéciale additionnelle sur les entrées en salle (TSA), les taxes sur les éditeurs et distributeurs de services de télévision, "
            "les taxes sur les services de vidéo à la demande et plateformes de partage de vidéos affectées au Centre national du cinéma et de l'image animée (CNC), "
            "ainsi que toute obligation légale ou réglementaire imposant aux chaînes ou plateformes de consacrer une part de leur chiffre d'affaires au financement de la production française. "
            "Tout soutien public éventuel au patrimoine cinématographique relève exclusivement de crédits budgétaires votés en loi de finances."
        ),
    },
    {
        "num": 38,
        "livre": "Livre IV — Cinéma, audiovisuel et liberté de création",
        "titre": "Abrogation du visa de censure préalable pour les adultes et protection des mineurs (SMA)",
        "nature": "UE + Constitution",
        "base": "Art. 6 bis & 28 ter dir. 2010/13/UE modifiée par dir. (UE) 2018/1808 ; Art. 11 DDHC",
        "texte": (
            "L'obligation d'obtenir un visa d'exploitation administratif préalable pour la projection publique d'une œuvre cinématographique destinée aux adultes est abrogée. "
            "Conformément à la directive (UE) 2018/1808, les exploitants de salles, éditeurs et plateformes de partage de vidéos mettent en œuvre des mesures proportionnées "
            "de protection des mineurs (signalétique d'âge claire, contrôle parental et vérification d'âge pour les contenus gravement préjudiciables), "
            "s'abstiennent de diffuser tout contenu incitant à la violence, à la haine ou à la commission d'une infraction terroriste et assurent l'accessibilité progressive de leurs services aux personnes handicapées, "
            "sans préjudice de l'intervention du juge judiciaire en cas d'infraction pénale avérée."
        ),
    },
    {
        "num": 39,
        "livre": "Livre IV — Cinéma, audiovisuel et liberté de création",
        "titre": "Quota minimal d'œuvres européennes en VOD (strict plancher UE 30 %)",
        "nature": "UE",
        "base": "Art. 13 § 1 dir. 2010/13/UE modifiée par dir. (UE) 2018/1808",
        "texte": (
            "Conformément à l'article 13 de la directive (UE) 2018/1808, les fournisseurs de services de médias audiovisuels à la demande relevant de la compétence de la France "
            "proposent une part d'au moins 30 % d'œuvres européennes dans leurs catalogues et assurent la mise en valeur de ces œuvres, "
            "à l'exclusion des entreprises ayant un faible chiffre d'affaires ou une faible audience. "
            "Pour les services de télévision linéaire, les radiodiffuseurs réservent, chaque fois que cela est réalisable, une proportion majoritaire de leur temps de diffusion à des œuvres européennes "
            "et au moins 10 % à des œuvres de producteurs indépendants conformément aux articles 16 et 17 de la directive 2010/13/UE. "
            "Les surtranspositions nationales imposant des quotas d'œuvres d'expression originale française ou des sous-quotas dépassant ce plancher européen sont abrogées."
        ),
    },
    {
        "num": 40,
        "livre": "Livre IV — Cinéma, audiovisuel et liberté de création",
        "titre": "Liberté d'implantation des salles de cinéma (fin de la CDACi)",
        "nature": "UE + Souplesse",
        "base": "Art. 14 dir. 2006/123/CE ; Suppression de l'autorisation d'aménagement cinématographique",
        "texte": (
            "L'autorisation préalable d'aménagement cinématographique (CDACi / CNACi) est abrogée. "
            "L'ouverture, l'extension ou la réorganisation d'une salle ou d'un complexe cinématographique relève exclusivement du permis de construire unique du Code de l'urbanisme."
        ),
    },
    {
        "num": 41,
        "livre": "Livre IV — Cinéma, audiovisuel et liberté de création",
        "titre": "Liberté tarifaire, billetterie et cartes d'abonnement cinéma",
        "nature": "Souplesse libérale",
        "base": "Fin de l'agrément administratif des cartes illimitées et du prix de référence imposé",
        "texte": (
            "Les exploitants de salles de cinéma fixent librement le prix de leurs billets, leurs formules d'abonnement illimité et la répartition contractuelle des recettes "
            "avec les distributeurs, sans agrément administratif ni prix de référence imposé."
        ),
    },
    {
        "num": 42,
        "livre": "Livre IV — Cinéma, audiovisuel et liberté de création",
        "titre": "Publicité, parrainage et placement de produit au plancher UE (SMA)",
        "nature": "UE",
        "base": "Art. 9, 11 & 23 dir. 2010/13/UE modifiée par dir. (UE) 2018/1808",
        "texte": (
            "Les règles applicables à la publicité télévisée, au parrainage et au placement de produit sont strictement alignées sur la directive (UE) 2018/1808 "
            "(plafond de 20 % entre 6 heures et 18 heures et entre 18 heures et minuit). "
            "Les interdictions nationales spécifiques de publicité télévisée pour la presse, l'édition littéraire et le cinéma sont abrogées."
        ),
    },
    {
        "num": 43,
        "livre": "Livre IV — Cinéma, audiovisuel et liberté de création",
        "titre": "Registre public numérique des œuvres cinématographiques",
        "nature": "Souplesse libérale",
        "base": "Sécurité des financements privés ; Open data",
        "texte": (
            "La publicité des contrats de production, de cession de droits et de nantissement portant sur les œuvres cinématographiques et audiovisuelles "
            "est assurée par un registre électronique unique tenu par l'INPI en données ouvertes, le CNC étant dissous."
        ),
    },
    {
        "num": 44,
        "livre": "Livre IV — Cinéma, audiovisuel et liberté de création",
        "titre": "Indépendance du régulateur audiovisuel (ARCOM recentrée)",
        "nature": "UE",
        "base": "Art. 30 dir. 2010/13/UE modifiée par dir. (UE) 2018/1808",
        "texte": (
            "Conformément à l'article 30 de la directive (UE) 2018/1808, l'autorité nationale de régulation audiovisuelle exerce de manière indépendante "
            "les seules missions requises par ladite directive (protection des mineurs, lutte contre l'incitation à la haine, suivi du quota européen de 30 % en VOD et coopération au sein de l'ERGA et du Comité européen pour les services de médias)."
        ),
    },

    # =========================================================================
    # LIVRE V — FISCALITÉ TRANSPARENTE, RECOURS ET TRANSITION (45-55)
    # =========================================================================
    {
        "num": 45,
        "livre": "Livre V — Fiscalité transparente, recours et transition",
        "titre": "Consentement à l'impôt et suppression des taxes affectées sectorielles",
        "nature": "Constitution",
        "base": "Art. 14 DDHC ; Art. 34 Constitution",
        "texte": (
            "Conformément à l'article 14 de la Déclaration des droits de l'homme et du citoyen, à l'article 34 de la Constitution et à la loi organique relative aux lois de finances, "
            "aucune cotisation consulaire obligatoire ni aucun prélèvement parafiscal ne peut être levé sur les activités artisanales, touristiques, sportives ou cinématographiques sans base législative expresse, "
            "et l'affectation d'une imposition de toute nature à un tiers autre que l'État ne peut résulter que d'une disposition de loi de finances."
        ),
    },
    {
        "num": 46,
        "livre": "Livre V — Fiscalité transparente, recours et transition",
        "titre": "Libre administration locale et aides volontaires",
        "nature": "Constitution",
        "base": "Art. 72 Constitution",
        "texte": (
            "Conformément à l'article 72 de la Constitution, les collectivités territoriales restent libres de financer sur leur budget propre "
            "des équipements sportifs, culturels ou de promotion touristique, dans le respect des règles européennes sur les aides d'État et sans obligation imposée par l'État."
        ),
    },
    {
        "num": 47,
        "livre": "Livre V — Fiscalité transparente, recours et transition",
        "titre": "Droit au recours juridictionnel effectif",
        "nature": "Constitution + UE",
        "base": "Art. 16 DDHC ; Art. 13 dir. 2006/123/CE",
        "texte": (
            "Toute décision administrative de refus d'autorisation, de refus de reconnaissance de qualification ou de sanction prise en application du présent code "
            "est motivée et susceptible d'un recours juridictionnel effectif, y compris en référé, devant le juge compétent."
        ),
    },
    {
        "num": 48,
        "livre": "Livre V — Fiscalité transparente, recours et transition",
        "titre": "Dépénalisation des infractions purement administratives",
        "nature": "Constitution + Souplesse",
        "base": "Art. 8 DDHC (nécessité et proportionnalité des peines)",
        "texte": (
            "Les délits pénaux sanctionnant l'exercice sans diplôme hors activités à haut risque, le défaut d'immatriculation administrative, "
            "le non-respect de la chronologie des médias ou l'absence de visa d'exploitation sont abrogés. "
            "Sans préjudice des infractions de mise en danger d'autrui et d'escroquerie réprimées par le Code pénal et de l'interdiction de vente d'alcool aux mineurs réprimée par le Code de la santé publique : "
            "1° la fabrication, la détention en vue de la cession, l'offre, la cession ou l'administration à un sportif, sans raison médicale dûment justifiée, "
            "de substances ou méthodes dopantes interdites au sens de la Convention internationale contre le dopage dans le sport sont punies de cinq ans d'emprisonnement et de 75 000 euros d'amende ; "
            "2° l'exercice rémunéré, sans la qualification de sécurité requise par les articles 8 et 27, d'une activité à haut risque est puni d'un an d'emprisonnement et de 15 000 euros d'amende."
        ),
    },
    {
        "num": 49,
        "livre": "Livre V — Fiscalité transparente, recours et transition",
        "titre": "Règlement amiable et médiation libre",
        "nature": "Souplesse libérale",
        "base": "Liberté contractuelle",
        "texte": (
            "Les différends relatifs aux contrats d'artisanat, de voyage, de sport professionnel ou de production audiovisuelle peuvent être réglés librement "
            "par médiation, transaction ou arbitrage sans recours préalable obligatoire imposé par l'État."
        ),
    },
    {
        "num": 50,
        "livre": "Livre V — Fiscalité transparente, recours et transition",
        "titre": "Suppression des comités, conseils et observatoires sectoriels",
        "nature": "Souplesse libérale",
        "base": "Simplification administrative & finances publiques",
        "texte": (
            "L'ensemble des conseils nationaux consultatifs, commissions de classement, comités paritaires sectoriels et observatoires publics "
            "créés par les quatre codes abrogés à l'article 54 sont dissous."
        ),
    },
    {
        "num": 51,
        "livre": "Livre V — Fiscalité transparente, recours et transition",
        "titre": "Clause de fermeture anti-inflation réglementaire",
        "nature": "Souplesse libérale",
        "base": "Sécurité juridique",
        "texte": (
            "Sans habilitation législative expresse, aucune disposition réglementaire ne peut rétablir une autorisation préalable, un diplôme obligatoire, un quota, un tarif imposé ou une taxe affectée "
            "dans les secteurs régis par le présent code."
        ),
    },
    {
        "num": 52,
        "livre": "Livre V — Fiscalité transparente, recours et transition",
        "titre": "Non-rétroactivité et sécurité des contrats et titres en cours",
        "nature": "Constitution",
        "base": "Art. 4, 16 & 17 DDHC (sécurité juridique)",
        "texte": (
            "Les contrats de voyage, contrats sportifs, accords de diffusion, baux, concessions de remontées mécaniques et aides publiques pluriannuelles légalement engagés "
            "avant l'entrée en vigueur du présent code demeurent régis par leurs stipulations initiales jusqu'à leur échéance. "
            "Les titulaires d'une licence de débit de boissons acquise à titre onéreux avant l'entrée en vigueur du présent code bénéficient d'une déduction fiscale exceptionnelle "
            "ou d'une indemnisation de la perte patrimoniale résiduelle selon les modalités déterminées par la loi de finances."
        ),
    },
    {
        "num": 53,
        "livre": "Livre V — Fiscalité transparente, recours et transition",
        "titre": "Liquidation ordonnée des organismes dissous",
        "nature": "Codification",
        "base": "Transition budgétaire transparente",
        "texte": (
            "Un décret en Conseil d'État organise dans un délai de douze mois la liquidation, la privatisation ou le transfert au budget général de l'État "
            "des actifs, archives patrimoniales et personnels des organismes dissous en application des articles 13, 20, 33 et 43, ainsi que la transformation des chambres de métiers et de l'artisanat prévue à l'article 9, dans le respect des droits acquis des salariés."
        ),
    },
    {
        "num": 54,
        "livre": "Livre V — Fiscalité transparente, recours et transition",
        "titre": "Abrogation intégrale des quatre codes sectoriels",
        "nature": "Codification",
        "base": "Abrogation Code artisanat (392) + Tourisme (641) + Sport (1 905) + Cinéma (2 057)",
        "texte": (
            (
                (
                    "Sont intégralement abrogés, à la date d'entrée en vigueur du présent code, l'ensemble des articles des parties législative et réglementaire du Code de l'artisanat, du Code du tourisme, du Code du sport et du Code du cinéma et de l'image animée, ainsi que toutes dispositions réglementaires contraires. "
                    "Demeurent toutefois en vigueur, jusqu'à leur recodification, les articles L. "
                    "232-1 à L. "
                    "232-31 du code du sport relatifs à l'Agence française de lutte contre le dopage, aux contrôles et à la procédure disciplinaire, ainsi que les articles L. "
                    "342-20 et suivants du code du tourisme, dans les conditions de l'article 23."
                )
            )
        ),
    },
    {
        "num": 55,
        "livre": "Livre V — Fiscalité transparente, recours et transition",
        "titre": "Entrée en vigueur",
        "nature": "Codification",
        "base": "Art. 34 Constitution ; sécurité juridique",
        "texte": (
            "Le présent code entre en vigueur le premier jour du septième mois suivant sa promulgation."
        ),
    },
    {
        "num": 56,
        "livre": "Livre V — Fiscalité transparente, recours et transition",
        "titre": "Dispositions transitoires pour les organismes dissous, registres et procédures en cours",
        "nature": "Codification",
        "base": "Art. 16 DDHC ; continuité juridique et sécurité des tiers",
        "texte": (
            "La personnalité morale des organismes dissous en application des articles 9, 13, 20, 33 et 43 subsiste pour les seuls besoins de leur liquidation pendant le délai maximal de douze mois prévu à l'article 53. "
            "Les inscriptions, cessions et nantissements portés au registre public du cinéma et de l'audiovisuel conservent leur plein effet et leur opposabilité aux tiers jusqu'à leur reprise intégrale par le registre électronique tenu par l'INPI en application de l'article 43. "
            "Les procédures disciplinaires antidopage, les instructions en cours et les instances juridictionnelles engagées avant la date prévue à l'article 55 se poursuivent devant les autorités et juridictions compétentes selon les règles de procédure antérieures jusqu'à leur terme."
        ),
    },
]
