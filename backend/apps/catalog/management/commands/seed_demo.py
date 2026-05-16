import os
from decimal import Decimal, ROUND_HALF_UP

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone
from django.utils.text import slugify

from apps.blog.models import BlogPost
from apps.catalog.models import Brand, Category, Product
from apps.promotions.models import Promotion
from apps.store.models import Store


VAT_RATE = Decimal("21.00")


def incl_to_excl(price: Decimal) -> Decimal:
    return (price / Decimal("1.21")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


class Command(BaseCommand):
    help = "Seed BricobaTech demo data."

    def handle(self, *args, **options):
        self.seed_store()
        categories = self.seed_categories()
        brands = self.seed_brands()
        products = self.seed_products(categories, brands)
        self.seed_promotions(products, categories)
        self.seed_blog(products)
        self.seed_admin()
        self.stdout.write(self.style.SUCCESS("Données de démonstration BricobaTech créées."))

    def seed_store(self):
        Store.objects.update_or_create(
            name="BricobaTech Forest",
            defaults={
                "address": "Chaussée de Bruxelles 123",
                "city": "Forest",
                "postal_code": "1190",
                "country": "Belgique",
                "phone": "+32 2 000 00 00",
                "email": "contact@bricobatech.be",
                "latitude": Decimal("50.812650"),
                "longitude": Decimal("4.324130"),
                "opening_hours": {
                    "lundi": "08:00 - 18:30",
                    "mardi": "08:00 - 18:30",
                    "mercredi": "08:00 - 18:30",
                    "jeudi": "08:00 - 18:30",
                    "vendredi": "08:00 - 18:30",
                    "samedi": "09:00 - 18:00",
                    "dimanche": "Fermé",
                },
            },
        )

    def seed_categories(self):
        data = [
            ("Jardin, terrasse & extérieur", []),
            ("Peintures, papiers peints & revêtements muraux", []),
            ("Matériaux de construction", ["Ciment, mortier, béton", "Plaques de plâtre", "Bois de construction", "Isolation", "Panneaux", "Étanchéité"]),
            ("Outillage, machines & atelier", ["Outillage à main", "Outillage électrique", "Machines d’atelier", "Accessoires et consommables", "Équipements de protection"]),
            ("Salle de bain & toilettes", []),
            ("Cuisine & électroménagers", []),
            ("Carrelages & revêtements de sol", []),
            ("Menuiserie", []),
            ("Quincaillerie", []),
            ("Électricité & éclairage", ["Câbles", "Tableaux électriques", "Disjoncteurs", "Prises et interrupteurs", "Éclairage LED"]),
            ("Plomberie", ["Tuyaux multicouche", "Raccords", "Pompes", "Robinetterie technique", "Évacuation"]),
            ("Chauffage & climatisation", ["Radiateurs", "Chauffage sol", "Thermostats", "Circulateurs", "Vannes thermostatiques"]),
            ("Pompes à chaleur", ["Air/eau", "Air/air", "Accessoires pompe à chaleur", "Ballons tampons", "Supports muraux", "Régulation & thermostats"]),
            ("Chaudières", ["Chaudières gaz condensation", "Chaudières électriques", "Accessoires chaudières", "Kits évacuation"]),
            ("Boilers thermodynamiques", ["Boilers 100L à 300L", "Groupes de sécurité", "Résistances", "Accessoires de raccordement"]),
            ("Ventilation & qualité de l’air", []),
            ("Isolation & économie d’énergie", []),
            ("Innovation verte", []),
        ]
        categories: dict[str, Category] = {}
        for index, (name, children) in enumerate(data, start=1):
            category, _ = Category.objects.update_or_create(
                slug=slugify(name),
                defaults={
                    "name": name,
                    "description": f"Sélection BricobaTech pour {name.lower()} avec un angle technique et durable.",
                    "image": f"https://placehold.co/640x420?text={slugify(name)}",
                    "is_active": True,
                    "sort_order": index,
                },
            )
            categories[name] = category
            for child_index, child in enumerate(children, start=1):
                subcategory, _ = Category.objects.update_or_create(
                    slug=slugify(child),
                    defaults={
                        "name": child,
                        "parent": category,
                        "description": f"Produits et accessoires pour {child.lower()}.",
                        "image": f"https://placehold.co/640x420?text={slugify(child)}",
                        "is_active": True,
                        "sort_order": child_index,
                    },
                )
                categories[child] = subcategory
        return categories

    def seed_brands(self):
        names = [
            "BricobaTech",
            "EcoHeat",
            "ThermoNova",
            "ForestPro",
            "Voltix",
            "AquaLine",
            "IsoGreen",
            "AtelierOne",
            "RenoMat",
        ]
        return {
            name: Brand.objects.update_or_create(
                slug=slugify(name),
                defaults={"name": name, "description": f"Marque fictive de démonstration {name}."},
            )[0]
            for name in names
        }

    def product_payloads(self):
        return [
            ("Pompe à chaleur air/eau BricobaTech EcoHeat 8 kW", "PAC-AE-008", "Air/eau", "BricobaTech", "Solution basse consommation pour rénovation compacte.", Decimal("4999.00"), Decimal("5799.00"), 8, "in_stock", True, True, True, "142 kg", "118 x 45 x 92 cm", "5 ans"),
            ("Pompe à chaleur air/eau BricobaTech EcoHeat 12 kW", "PAC-AE-012", "Air/eau", "BricobaTech", "Puissance renforcée pour maison familiale bien isolée.", Decimal("6499.00"), Decimal("7399.00"), 4, "low_stock", True, True, True, "166 kg", "124 x 48 x 98 cm", "5 ans"),
            ("Pompe à chaleur air/air monosplit 3,5 kW", "PAC-AA-035", "Air/air", "EcoHeat", "Chauffage et rafraîchissement efficaces pour une pièce.", Decimal("1199.00"), Decimal("1399.00"), 12, "in_stock", True, True, True, "38 kg", "78 x 29 x 55 cm", "3 ans"),
            ("Boiler thermodynamique mural 150 L", "BT-M-150", "Boilers 100L à 300L", "ThermoNova", "Eau chaude sanitaire performante pour ménage de 2 à 3 personnes.", Decimal("1699.00"), Decimal("1899.00"), 6, "in_stock", True, True, True, "72 kg", "60 x 62 x 132 cm", "5 ans cuve"),
            ("Boiler thermodynamique sur socle 200 L", "BT-S-200", "Boilers 100L à 300L", "ThermoNova", "Grande réserve avec appoint électrique intégré.", Decimal("2199.00"), Decimal("2499.00"), 5, "in_stock", True, True, True, "96 kg", "64 x 66 x 158 cm", "5 ans cuve"),
            ("Chaudière gaz condensation 24 kW", "CHA-GC-024", "Chaudières gaz condensation", "ThermoNova", "Chaudière compacte à haut rendement pour rénovation.", Decimal("1499.00"), Decimal("1699.00"), 7, "in_stock", True, True, False, "36 kg", "40 x 35 x 70 cm", "2 ans"),
            ("Thermostat connecté Wi-Fi", "REG-WIFI-01", "Régulation & thermostats", "Voltix", "Pilotage chauffage à distance avec programmation hebdomadaire.", Decimal("129.00"), None, 24, "in_stock", True, True, True, "0,4 kg", "12 x 9 x 2 cm", "2 ans"),
            ("Ballon tampon 100 L", "BAL-T-100", "Ballons tampons", "EcoHeat", "Stabilise les cycles d’une pompe à chaleur.", Decimal("429.00"), None, 9, "in_stock", True, True, True, "31 kg", "52 x 52 x 88 cm", "2 ans"),
            ("Kit support mural pompe à chaleur", "SUP-PAC-MUR", "Supports muraux", "ForestPro", "Support anti-vibrations pour unité extérieure.", Decimal("119.00"), None, 18, "in_stock", True, True, False, "8 kg", "80 x 45 x 12 cm", "2 ans"),
            ("Groupe de sécurité boiler", "SEC-BOL-01", "Groupes de sécurité", "AquaLine", "Protection obligatoire pour installation eau chaude sanitaire.", Decimal("34.90"), None, 40, "in_stock", True, True, False, "0,8 kg", "18 x 10 x 8 cm", "2 ans"),
            ("Circulateur chauffage basse consommation", "CIR-LOW-25", "Circulateurs", "EcoHeat", "Circulateur électronique avec modes pression variable.", Decimal("179.00"), Decimal("209.00"), 11, "in_stock", True, True, True, "2,6 kg", "18 x 12 x 14 cm", "3 ans"),
            ("Radiateur panneau type 22", "RAD-T22-100", "Radiateurs", "ThermoNova", "Radiateur acier compact pour chauffage central.", Decimal("149.00"), None, 16, "in_stock", True, True, False, "24 kg", "100 x 60 x 10 cm", "2 ans"),
            ("Vanne thermostatique", "VAN-THERM-01", "Vannes thermostatiques", "AquaLine", "Réglage précis pièce par pièce.", Decimal("24.90"), None, 52, "in_stock", True, True, True, "0,3 kg", "8 x 5 x 5 cm", "2 ans"),
            ("Tuyau multicouche 16 mm", "TMC-16-50", "Tuyaux multicouche", "AquaLine", "Couronne de 50 m pour sanitaire et chauffage.", Decimal("69.00"), None, 30, "in_stock", True, True, False, "6 kg", "50 m", "2 ans"),
            ("Raccord multicouche à sertir", "RAC-MC-16", "Raccords", "AquaLine", "Raccord laiton pour réseaux multicouches.", Decimal("4.90"), None, 120, "in_stock", True, True, False, "0,08 kg", "16 mm", "2 ans"),
            ("Tableau électrique pré-équipé", "TAB-PRE-18", "Tableaux électriques", "Voltix", "Coffret résidentiel avec rails et protections de base.", Decimal("229.00"), Decimal("259.00"), 8, "low_stock", True, True, False, "5 kg", "38 x 28 x 10 cm", "2 ans"),
            ("Disjoncteur 16A", "DISJ-16A", "Disjoncteurs", "Voltix", "Protection circuit prises ou éclairage selon configuration.", Decimal("9.90"), None, 96, "in_stock", True, True, False, "0,12 kg", "1 module", "2 ans"),
            ("Câble XVB 3G2.5", "XVB-3G25-50", "Câbles", "Voltix", "Rouleau de 50 m pour installation résidentielle.", Decimal("89.00"), None, 22, "in_stock", True, True, False, "7 kg", "50 m", "2 ans"),
            ("Spot LED encastrable", "LED-ENC-07", "Éclairage LED", "Voltix", "Spot basse consommation orientable blanc neutre.", Decimal("14.90"), None, 80, "in_stock", True, True, True, "0,2 kg", "Diamètre 82 mm", "2 ans"),
            ("Panneau isolant PIR 120 mm", "PIR-120", "Isolation", "IsoGreen", "Panneau haute performance pour toiture ou mur.", Decimal("32.90"), Decimal("36.90"), 60, "in_stock", True, True, True, "3,2 kg", "120 x 60 x 12 cm", "10 ans"),
            ("Plaque de plâtre hydrofuge", "PLAT-HYD-13", "Plaques de plâtre", "RenoMat", "Plaque résistante à l’humidité pour pièces d’eau.", Decimal("15.90"), None, 75, "in_stock", True, True, False, "22 kg", "260 x 120 x 1,25 cm", "2 ans"),
            ("Sac de ciment 25 kg", "CIM-25", "Ciment, mortier, béton", "RenoMat", "Ciment polyvalent pour maçonnerie et petits travaux.", Decimal("7.99"), None, 180, "in_stock", True, False, False, "25 kg", "25 kg", "N/A"),
            ("Mortier prêt à l’emploi", "MORT-25", "Ciment, mortier, béton", "RenoMat", "Mortier sec pour réparations et assemblages.", Decimal("8.99"), None, 140, "in_stock", True, False, False, "25 kg", "25 kg", "N/A"),
            ("Mousse PU isolation", "MPU-750", "Étanchéité", "IsoGreen", "Mousse expansive pour joints, calfeutrement et isolation.", Decimal("9.49"), None, 65, "in_stock", True, True, True, "0,9 kg", "750 ml", "2 ans"),
            ("Perceuse-visseuse sans fil", "OUT-PV-18", "Outillage électrique", "AtelierOne", "Perceuse 18 V avec deux batteries pour chantier léger.", Decimal("129.00"), Decimal("159.00"), 13, "in_stock", True, True, False, "2,8 kg", "Coffret 34 x 28 cm", "3 ans"),
            ("Meuleuse d’angle", "OUT-MEU-125", "Outillage électrique", "AtelierOne", "Meuleuse 125 mm pour métal, carrelage et maçonnerie.", Decimal("59.00"), None, 17, "in_stock", True, True, False, "2,1 kg", "125 mm", "2 ans"),
            ("Niveau laser", "OUT-LAS-360", "Outillage à main", "AtelierOne", "Laser lignes croisées pour pose et alignement.", Decimal("89.00"), Decimal("109.00"), 10, "in_stock", True, True, False, "1,2 kg", "17 x 12 x 9 cm", "2 ans"),
            ("Cutter professionnel", "OUT-CUT-PRO", "Outillage à main", "AtelierOne", "Cutter robuste avec lame rétractable.", Decimal("8.90"), None, 90, "in_stock", True, True, False, "0,2 kg", "18 cm", "2 ans"),
            ("Gants de protection", "EPI-GANT-10", "Équipements de protection", "ForestPro", "Gants anti-abrasion pour chantier et manutention.", Decimal("6.90"), None, 150, "in_stock", True, True, False, "0,1 kg", "Taille 10", "N/A"),
            ("Peinture murale blanche 10 L", "PEINT-BL-10", "Peintures, papiers peints & revêtements muraux", "RenoMat", "Peinture mate lavable pour murs intérieurs.", Decimal("39.90"), Decimal("49.90"), 32, "in_stock", True, True, False, "14 kg", "10 L", "2 ans"),
            ("Primer universel", "PRIM-UNI-5", "Peintures, papiers peints & revêtements muraux", "RenoMat", "Sous-couche pour murs neufs ou rénovés.", Decimal("24.90"), None, 28, "in_stock", True, True, False, "7 kg", "5 L", "2 ans"),
            ("Rouleau peinture", "ROUL-PAINT-18", "Peintures, papiers peints & revêtements muraux", "ForestPro", "Rouleau microfibre pour finition régulière.", Decimal("7.90"), None, 70, "in_stock", True, True, False, "0,2 kg", "18 cm", "N/A"),
            ("Carrelage sol gris 60x60", "CAR-GR-6060", "Carrelages & revêtements de sol", "RenoMat", "Carrelage grès cérame aspect béton.", Decimal("29.90"), None, 95, "in_stock", True, True, False, "22 kg/m2", "60 x 60 cm", "10 ans"),
            ("Colle carrelage flexible", "COL-FLEX-25", "Carrelages & revêtements de sol", "RenoMat", "Colle C2 flexible pour sols et murs.", Decimal("18.90"), None, 66, "in_stock", True, False, False, "25 kg", "25 kg", "N/A"),
            ("Parquet stratifié chêne clair", "PAR-CHC-8", "Carrelages & revêtements de sol", "RenoMat", "Sol stratifié lumineux pour pièces de vie.", Decimal("17.90"), Decimal("21.90"), 74, "in_stock", True, True, False, "8 kg/paquet", "8 mm", "15 ans"),
            ("Robinet mitigeur cuisine", "ROB-CUIS-01", "Cuisine & électroménagers", "AquaLine", "Mitigeur cuisine chrome avec bec orientable.", Decimal("79.00"), None, 14, "in_stock", True, True, False, "1,7 kg", "32 cm", "5 ans"),
            ("Colonne de douche thermostatique", "DOU-THERM-01", "Salle de bain & toilettes", "AquaLine", "Colonne complète avec sécurité anti-brûlure.", Decimal("189.00"), Decimal("229.00"), 9, "low_stock", True, True, False, "6 kg", "110 cm", "5 ans"),
            ("Meuble salle de bain 80 cm", "MEUB-SDB-80", "Salle de bain & toilettes", "AquaLine", "Meuble suspendu avec vasque céramique.", Decimal("349.00"), None, 3, "low_stock", True, True, False, "42 kg", "80 x 46 x 55 cm", "2 ans"),
            ("Abri de jardin métal", "ABRI-MET-5", "Jardin, terrasse & extérieur", "ForestPro", "Abri compact pour outils et équipements extérieurs.", Decimal("399.00"), Decimal("449.00"), 5, "in_stock", True, True, False, "58 kg", "250 x 190 x 190 cm", "5 ans"),
            ("Nettoyeur haute pression", "NHP-140", "Jardin, terrasse & extérieur", "AtelierOne", "Nettoyeur 140 bar pour terrasse, façade et véhicule.", Decimal("149.00"), None, 11, "in_stock", True, True, False, "9 kg", "38 x 32 x 72 cm", "2 ans"),
            ("Module ventilation simple flux", "VENT-SF-01", "Ventilation & qualité de l’air", "EcoHeat", "Extraction continue pour pièces humides.", Decimal("179.00"), None, 8, "in_stock", True, True, True, "3 kg", "28 x 28 x 18 cm", "2 ans"),
            ("Borne de recharge murale 7,4 kW", "GREEN-EV-74", "Innovation verte", "Voltix", "Wallbox résidentielle monophasée avec protection intégrée.", Decimal("699.00"), Decimal("799.00"), 6, "on_order", True, True, True, "6,4 kg", "32 x 22 x 12 cm", "3 ans"),
        ]

    def seed_products(self, categories, brands):
        products = {}
        for index, item in enumerate(self.product_payloads(), start=1):
            (
                name,
                sku,
                category_name,
                brand_name,
                short_description,
                price_incl,
                old_price,
                stock,
                availability,
                pickup,
                delivery,
                green,
                weight,
                dimensions,
                warranty,
            ) = item
            promo = old_price is not None
            grant = green and category_name in {
                "Air/eau",
                "Air/air",
                "Boilers 100L à 300L",
                "Isolation",
                "Circulateurs",
                "Éclairage LED",
                "Vannes thermostatiques",
                "Innovation verte",
            }
            product, _ = Product.objects.update_or_create(
                sku=sku,
                defaults={
                    "name": name,
                    "slug": slugify(name),
                    "category": categories[category_name],
                    "brand": brands[brand_name],
                    "short_description": short_description,
                    "description": (
                        f"{name} est un produit de démonstration BricobaTech conçu pour illustrer "
                        "un catalogue belge orienté rénovation, efficacité énergétique et chantier local. "
                        "Les caractéristiques doivent être confirmées par un conseiller technique avant achat."
                    ),
                    "price_incl_vat": price_incl,
                    "price_excl_vat": incl_to_excl(price_incl),
                    "vat_rate": VAT_RATE,
                    "old_price_incl_vat": old_price,
                    "stock": stock,
                    "availability_status": availability,
                    "pickup_available": pickup,
                    "delivery_available": delivery,
                    "delivery_delay": "Retrait à Forest ou livraison 2 à 5 jours ouvrables" if delivery else "Retrait magasin uniquement",
                    "technical_specs": {
                        "usage": category_name,
                        "niveau": "MVP démonstration",
                        "compatibilite": "Rénovation résidentielle belge",
                        "conseil": "Vérifier dimensions, puissance et raccordements avant commande",
                    },
                    "tags": [slugify(category_name), "bricobatech", "forest"],
                    "image": f"https://placehold.co/640x640/F5F7F8/12324A?text={slugify(name)[:42]}",
                    "rating_average": Decimal("4.10") + Decimal(index % 8) / Decimal("10"),
                    "review_count": 3 + index * 2,
                    "is_featured": index in {1, 2, 4, 7, 11, 20, 25, 33},
                    "is_promo": promo,
                    "is_green_energy": green,
                    "is_grant_eligible": grant,
                    "weight": weight,
                    "dimensions": dimensions,
                    "warranty": warranty,
                },
            )
            products[sku] = product
        return products

    def seed_promotions(self, products, categories):
        now = timezone.now()
        promo, _ = Promotion.objects.update_or_create(
            slug="promo-energie-verte-printemps",
            defaults={
                "title": "Promo énergie verte",
                "description": "Jusqu’à -15% sur une sélection pompes à chaleur, boilers thermodynamiques et accessoires basse consommation.",
                "discount_type": "percent",
                "discount_value": Decimal("15.00"),
                "starts_at": now - timezone.timedelta(days=7),
                "ends_at": now + timezone.timedelta(days=30),
                "is_active": True,
            },
        )
        promo.products.set([product for product in products.values() if product.is_promo])
        promo.categories.set([categories["Pompes à chaleur"], categories["Boilers thermodynamiques"], categories["Innovation verte"]])

    def seed_blog(self, products):
        posts = [
            ("Comment choisir une pompe à chaleur pour une maison à Bruxelles ?", "Dimensionnement, isolation, régime d’eau et contraintes urbaines: les points à clarifier avant devis.", ["PAC-AE-008", "PAC-AE-012", "REG-WIFI-01"]),
            ("Boiler thermodynamique : avantages, installation et économies", "Comprendre le principe, l’emplacement idéal et les usages pertinents en rénovation.", ["BT-M-150", "BT-S-200", "SEC-BOL-01"]),
            ("Chaudière gaz condensation ou pompe à chaleur : que choisir ?", "Comparer investissement, confort, émission et compatibilité avec l’installation existante.", ["CHA-GC-024", "PAC-AE-008"]),
            ("Bien isoler avant de changer son système de chauffage", "Pourquoi l’enveloppe du bâtiment reste le premier levier d’économie.", ["PIR-120", "MPU-750"]),
            ("Les primes énergie en Belgique : points à vérifier avant achat", "Un guide pratique sur les documents, conditions techniques et preuves d’installation.", ["PAC-AE-008", "BT-S-200", "PIR-120"]),
            ("Comment dimensionner un radiateur ?", "Méthode simple pour éviter les pièces froides et optimiser les températures basses.", ["RAD-T22-100", "VAN-THERM-01"]),
            ("Guide des tuyaux multicouches pour rénovation", "Applications, raccords, outillage et bonnes pratiques sur chantier.", ["TMC-16-50", "RAC-MC-16"]),
            ("10 outils indispensables pour rénover son habitation", "La base utile pour préparer, percer, mesurer, protéger et finir correctement.", ["OUT-PV-18", "OUT-LAS-360", "EPI-GANT-10"]),
        ]
        for index, (title, excerpt, skus) in enumerate(posts):
            post, _ = BlogPost.objects.update_or_create(
                slug=slugify(title),
                defaults={
                    "title": title,
                    "excerpt": excerpt,
                    "content": (
                        f"{excerpt}\n\nChez BricobaTech Forest, ce contenu de démonstration aide à préparer "
                        "un achat technique. Pour un projet réel, vérifiez toujours la puissance, la conformité, "
                        "les dimensions et les conditions des primes avec un professionnel agréé."
                    ),
                    "cover_image": f"https://placehold.co/1200x630/12324A/FFFFFF?text={slugify(title)[:48]}",
                    "category": "Énergie verte" if index < 5 else "Guides chantier",
                    "tags": ["conseils", "rénovation", "belgique"],
                    "published_at": timezone.now() - timezone.timedelta(days=index + 1),
                    "is_published": True,
                },
            )
            post.related_products.set([products[sku] for sku in skus if sku in products])

    def seed_admin(self):
        if os.getenv("CREATE_DEMO_ADMIN", "false").lower() != "true":
            return
        User = get_user_model()
        email = os.getenv("DJANGO_SUPERUSER_EMAIL", "admin@bricobatech.be")
        password = os.getenv("DJANGO_SUPERUSER_PASSWORD", "admin1234")
        if not User.objects.filter(email=email).exists():
            User.objects.create_superuser(email=email, password=password, first_name="Admin", last_name="BricobaTech")
