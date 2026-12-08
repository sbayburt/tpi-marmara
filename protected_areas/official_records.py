"""Official protected-area records used to verify the OpenStreetMap-derived inventory.

Compiled on 6 December 2026 from the provincial environmental status reports
(Il Cevre Durum Raporu) published by the provincial directorates of the Ministry
of Environment, Urbanisation and Climate Change, the national reports cited below,
and the legal instruments named in the entries.  Areas are in hectares as stated
in the source; None = not stated in the source.
"""

SOURCES = {
    "IST24": ("Istanbul Provincial Directorate of Environment, Urbanisation and Climate Change (2025) "
              "Istanbul Ili 2024 Yili Cevre Durum Raporu. Section E.3-E.6.",
              "https://webdosya.csb.gov.tr/v2/ced/2025/12/STANBUL-L-DR-2024-20251226105951.pdf"),
    "IST25": ("Istanbul Provincial Directorate of Environment, Urbanisation and Climate Change (2026) "
              "Istanbul Ili 2025 Yili Cevre Durum Raporu. Section E.3-E.6.",
              "https://webdosya.csb.gov.tr/v2/ced/2026/11/STANBUL-L-DR-2025-2-20261123150712.pdf"),
    "KOC24": ("Kocaeli Provincial Directorate (2025) Kocaeli Ili 2024 Yili Cevre Durum Raporu. Section E.3-E.6.",
              "https://webdosya.csb.gov.tr/db/ced/icerikler/kocael--2024-yil_-cevre-durum-raporu-1-20251215124111.pdf"),
    "SAK25": ("Sakarya Provincial Directorate (2026) Sakarya Ili 2025 Yili Cevre Durum Raporu. Section E.3-E.6.",
              "https://webdosya.csb.gov.tr/v2/ced/2026/10/SAKARYA-L-DR-2025-20261007103934.pdf"),
    "YAL25": ("Yalova Provincial Directorate (2026) Yalova Ili 2025 Yili Cevre Durum Raporu. Section E.3-E.6.",
              "https://webdosya.csb.gov.tr/v2/ced/2026/11/Yalova_icdr2025-20261106171129.pdf"),
    "BUR24": ("Bursa Provincial Directorate (2026) Bursa Ili 2024 Yili Cevre Durum Raporu. Section E.3-E.6.",
              "https://webdosya.csb.gov.tr/v2/ced/2026/01/Bursa_icdr2024-20260105103207.pdf"),
    "BIL25": ("Bilecik Provincial Directorate (2026) Bilecik Ili 2025 Yili Cevre Durum Raporu. Section E.3-E.6.",
              "https://webdosya.csb.gov.tr/v2/ced/2026/08/B-LEC-K-2025-L-DR-20260819135829.pdf"),
    "BAL25": ("Balikesir Provincial Directorate (2026) Balikesir Ili 2025 Yili Cevre Durum Raporu. Section E.3-E.6.",
              "https://webdosya.csb.gov.tr/v2/ced/2026/08/BALIKES-R-L-DR-2025-20260819145650.pdf"),
    "CAN25": ("Canakkale Provincial Directorate (2026) Canakkale Ili 2025 Yili Cevre Durum Raporu. Section E.3-E.6.",
              "https://webdosya.csb.gov.tr/v2/ced/2026/11/ANAKKALE-2025-L-DR-20261111144244.pdf"),
    "TEK25": ("Tekirdag Provincial Directorate (2026) Tekirdag Ili 2025 Yili Cevre Durum Raporu. Section E.3-E.6.",
              "https://webdosya.csb.gov.tr/v2/ced/2026/11/TEK-RDA-2025-L-DR-20261123114056.pdf"),
    "EDI25": ("Edirne Provincial Directorate (2026) Edirne Ili 2025 Yili Cevre Durum Raporu. Section E.3-E.6.",
              "https://webdosya.csb.gov.tr/v2/ced/2026/08/Edirne_icdr2025-20260814102441.pdf"),
    "KIR25": ("Kirklareli Provincial Directorate (2026) Kirklareli Ili 2025 Yili Cevre Durum Raporu. Section E.3-E.6.",
              "https://webdosya.csb.gov.tr/v2/ced/2026/10/KIRKLAREL-2025-L-DR-20261021101309.pdf"),
    "TCDR7": ("Ministry of Environment, Urbanisation and Climate Change (2025) Turkiye Cevre Durum Raporu (7th State of the "
              "Environment Report). National totals for 2024.",
              "https://webdosya.csb.gov.tr/db/ced/icerikler/7.turkiye_cevre_durum_raporu-20251219134410.pdf"),
    "TKDR23": ("General Directorate of Nature Conservation and National Parks (2023) Nature Conservation Status Report. "
               "National totals by protection status.",
               "https://tarimorman.gov.tr/DKMP/Belgeler/Tabiat%20Koruma%20Durum%20Raporu/TKDR_EN_2023.pdf"),
    "BKK2018": ("Council of Ministers Decision No. 2018/11856 on the boundaries of the Istanbul Catalca Cilingoz Wildlife "
                "Development Area. Official Gazette 25 June 2018, No. 30459 (bis).", ""),
    "PD4758": ("Presidential Decree No. 4758 of 4 November 2021 (Official Gazette 5 November 2021, No. 31650) declaring the "
               "Sea of Marmara and Islands Special Environmental Protection Area; boundary revised by Presidential Decree "
               "No. 8948 of 6 September 2024 (Official Gazette 7 September 2024, No. 32655).", ""),
    "BKK2010": ("Council of Ministers Decision No. 2010/1089 declaring the Saros Gulf Special Environmental Protection Area "
                "(Official Gazette 22 December 2010).", ""),
    "PD11627": ("Presidential Decree No. 11627 of 15 August 2026 determining the North Aegean Marine National Park "
                "(Official Gazette 16 August 2026, No. 33342).", ""),
    "LAW6546": ("Law No. 6546 of 19 June 2014 establishing the Directorate of the Canakkale Wars Gallipoli Historical Site "
                "(Official Gazette 28 June 2014, No. 29044); the former historical national park became a Historical Site.", ""),
    "WHC849": ("UNESCO World Heritage Centre. Archaeological Site of Troy, property No. 849, inscribed 1998.",
               "https://whc.unesco.org/en/list/849"),
    "WDPA": ("UNEP-WCMC and IUCN (2026) World Database on Protected Areas, October 2026 release, records for Turkiye "
             "(Ramsar sites).", "https://www.protectedplanet.net"),
    "OSMSRC": ("Source recorded by the OpenStreetMap contributor in the 'source' tag of the object (decision documents of the "
               "Ministry published at webdosya.csb.gov.tr/db/turkce/sitalani/).", ""),
}

# status codes
STATUS = {
    "NP": "National park (Law No. 2873)",
    "MNP": "Marine national park (Law No. 2873)",
    "NatP": "Nature park (Law No. 2873)",
    "NCA": "Nature conservation area (Law No. 2873)",
    "NM": "Natural monument (Law No. 2873)",
    "WDA": "Wildlife development area (Law No. 4915)",
    "RAM": "Ramsar site (wetland of international importance)",
    "WETN": "Wetland of national importance (Wetlands Regulation)",
    "WETL": "Wetland of local importance (Wetlands Regulation)",
    "SEPA": "Special Environmental Protection Area (Decree-Law No. 383)",
    "NS": "Natural site (Law No. 2863)",
    "HIST": "Historical Site (Law No. 6546)",
    "WH": "World Heritage property",
}

# Official records for the eleven provinces.
# (status, official name, province, district, area_ha, year, source, location, osm ids)
# location: "in" = inside the analysis window, "out" = outside it, "edge" = at the limit of the window (see note)
R = []
def add(status, name, prov, dist, area, year, src, loc, osm=(), note=""):
    R.append(dict(status=status, name=name, province=prov, district=dist, area_ha=area, year=year, source=src,
                  location=loc, osm=tuple(osm), note=note))

# ---- national parks
add("NP", "Uludağ Millî Parkı", "Bursa", "Osmangazi, Kestel, Yıldırım", 12762, 1961, "BUR24", "in", ["way/126629460"])
add("NP", "Kuşcenneti Millî Parkı", "Balıkesir", "Bandırma, Manyas, Gönen", 17058.4, None, "BAL25", "in", ["relation/1715007"],
    "boundary enlarged to the whole lake in 2005; lies within the Lake Manyas (Kuş) Ramsar site")
add("NP", "Troya Tarihî Millî Parkı", "Çanakkale", "—", 13517.2, None, "CAN25", "in", ["way/126646011"])
add("NP", "Gala Gölü Millî Parkı", "Edirne", "Enez, İpsala", 5923.49, 2005, "EDI25", "in", ["way/126625397"],
    "boundary revised in 2020; lies within the Meriç Delta wetland")
add("NP", "Kazdağı Millî Parkı", "Balıkesir", "Edremit", 20934.83, 1993, "BAL25", "out", ["relation/1715819"])
add("NP", "İğneada Longoz Ormanları Millî Parkı", "Kırklareli", "Demirköy", 3155, 2007, "KIR25", "out", ["relation/1715854"])
add("MNP", "Kuzey Ege Deniz Millî Parkı", "Çanakkale, Tekirdağ", "—", 174214, 2026, "PD11627", "in", ["way/1550497166"],
    "marine; declared after the reference year of the provincial reports")
add("HIST", "Çanakkale Savaşları Gelibolu Tarihî Alanı", "Çanakkale", "—", None, 2014, "LAW6546", "in",
    ["relation/1715983"], "Gelibolu Peninsula Historical National Park from 1973 to 2014")
add("WH", "Archaeological Site of Troy", "Çanakkale", "—", None, 1998, "WHC849", "in", ["way/423938794"],
    "lies within Troya Historical National Park")

# ---- nature parks: İstanbul (27; IST24 list, count confirmed by IST25)
for nm, d, a, y, o in [
    ("Avcıkoru", "Şile", 649.00, 2011, []), ("Ayvadbendi", "Sarıyer", 50, 2011, ["way/1356063070"]),
    ("Bentler", "Sarıyer", 16.30, 2011, ["way/1356060150"]), ("Büyükada", "Adalar", 4.45, 2011, ["way/1551817183"]),
    ("Çilingoz", "Çatalca", 17.75, 2011, []), ("Danamandıra", "Silivri", 381, 2015, ["way/706667093"]),
    ("Değirmenburnu", "Adalar", 12.28, 2011, ["way/236932784"]), ("Dilburnu", "Adalar", 6.88, 2011, []),
    ("Elmasburnu", "Beykoz", 13.34, 2011, ["way/1118335213"]), ("Falih Rıfkı Atay", "Sarıyer", 16.33, 2011, ["way/1356249624"]),
    ("Fatih Çeşmesi", "Sarıyer", 29.5, 2011, ["relation/18639532"]), ("Fatih Sultan Mehmet", "Sarıyer", 111.85, 2011, []),
    ("Göktürk Göleti", "Eyüpsultan", 79.16, 2011, ["relation/20385142"]), ("Göztepe", "Beykoz", 59.03, 2013, ["way/1184809110"]),
    ("Hacetderesi", "Tuzla", 16.01, 2012, []), ("Irmak", "Sarıyer", 10, 2011, ["way/1356062443"]),
    ("Kirazlıbent", "Sarıyer", 19.14, 2011, ["relation/18639559"]), ("Kömürcübent", "Sarıyer", 2.9, 2011, ["way/1330251746"]),
    ("Marmaracık Koyu", "Sarıyer", 27.37, 2011, []), ("Mehmet Akif Ersoy", "Sarıyer", 23.14, 2011, ["relation/20234873"]),
    ("Mihrabat", "Beykoz", 20.12, 2011, []), ("Neşetsuyu", "Sarıyer", 67.47, 2011, ["way/1356249623"]),
    ("Türkmenbaşı", "Sarıyer", 5.6, 1998, ["relation/20234870"]), ("Park Ormanı", "Sarıyer", 148.12, 2008, ["relation/20234872"]),
    ("Polonezköy", "Beykoz", 2931.32, 1994, ["relation/20448972"]), ("Şamlar", "Arnavutköy", 335, 2011, ["relation/20065162"]),
    ("Kağıthane Hasdal", "Eyüpsultan, Sarıyer, Kağıthane", 362.64, 2024, []),
]:
    loc = "edge" if nm == "Çilingoz" else "in"
    note = {"Çilingoz": "on the Black Sea shore at about 41.52° N, just north of the analysis window",
            "Marmaracık Koyu": "lies within the Sarıyer Feneryolu Wildlife Development Area"}.get(nm, "")
    add("NatP", nm + " Tabiat Parkı", "İstanbul", d, a, y, "IST24", loc, o, note)
# Kocaeli (7)
for nm, d, a, o in [("Ballıkayalar", "Gebze, Dilovası", 1603, ["relation/13794225"]), ("Beşkayalar", "Başiskele, Gölcük", 1099, ["relation/2125130"]),
                    ("Kuzuyayla", "Kartepe", 109.7, ["way/1081156428"]), ("Suadiye", "Kartepe", 36.98, ["way/1055527419"]),
                    ("Ormanya", "Kartepe", 189.8, ["way/635508365"]), ("Gaziler Dağı", "Gebze", 104, []), ("Eriklitepe", "Gölcük", 63, [])]:
    add("NatP", nm + " Tabiat Parkı", "Kocaeli", d, a, None, "KOC24", "in", o)
# Sakarya (3)
add("NatP", "İl Ormanı Tabiat Parkı", "Sakarya", "Sapanca, Arifiye", 103, 2011, "SAK25", "in")
add("NatP", "Poyrazlar Tabiat Parkı", "Sakarya", "Adapazarı", 231, 2011, "SAK25", "in")
add("NatP", "Kuzuluk Tabiat Parkı", "Sakarya", "Akyazı", 11.85, 2011, "SAK25", "out")
# Bursa (2)
add("NatP", "Sadağı Kanyonu Tabiat Parkı", "Bursa", "Orhaneli", None, None, "BUR24", "in", ["way/431791573"])
add("NatP", "Suuçtu Tabiat Parkı", "Bursa", "Mustafakemalpaşa", None, 2011, "BUR24", "in", [],
    "the park and its surroundings are also a first-degree natural site")
# Yalova (4)
add("NatP", "Delmece Yaylası Tabiat Parkı", "Yalova", "Çınarcık, Armutlu", 49.57, 2011, "YAL25", "in")
add("NatP", "Harmankaya Tabiat Parkı", "Yalova", "Termal", 3.6, 2011, "YAL25", "in")
add("NatP", "Ortaburun Tabiat Parkı", "Yalova", "Çınarcık", 152.67, 2023, "YAL25", "in")
add("NatP", "Karlık Yaylası Tabiat Parkı", "Yalova", "Çınarcık", 34.41, 2023, "YAL25", "in")
# Bilecik (4)
add("NatP", "Küçükelmalı Tabiat Parkı", "Bilecik", "Pazaryeri", 61.9, 2011, "BIL25", "in", ["way/727049334"])
add("NatP", "Harmankaya Kanyonu Tabiat Parkı", "Bilecik", "Yenipazar, İnhisar", 397.6, 2012, "BIL25", "in", ["way/1023310524"],
    "inside the analysis window but outside the 128 district units")
add("NatP", "Kınık Şelalesi Tabiat Parkı", "Bilecik", "Merkez", 111.1, 2018, "BIL25", "in")
add("NatP", "Erikli Tabiat Parkı", "Bilecik", "Bozüyük", 67.4, 2018, "BIL25", "in", [], "location taken from the district; close to the southern limit of the window")
# Balıkesir (4)
add("NatP", "Ayvalık Adaları Tabiat Parkı", "Balıkesir", "Ayvalık", 19624.27, 1995, "BAL25", "out", ["relation/2125129", "way/274952769"],
    "also a first-degree natural site")
add("NatP", "Sarımsaklı Tabiat Parkı", "Balıkesir", "Ayvalık", 1.84, 2011, "BAL25", "out")
add("NatP", "Değirmenboğazı Tabiat Parkı", "Balıkesir", "Karesi", 24.89, 2011, "BAL25", "out", ["relation/16382435"])
add("NatP", "Darıdere Tabiat Parkı", "Balıkesir", "Edremit", 10.44, 2011, "BAL25", "out")
# Çanakkale (2)
add("NatP", "Ayazmapınarı Tabiat Parkı", "Çanakkale", "Bayramiç", 5.85, None, "CAN25", "out", ["way/1007325842"])
add("NatP", "Denizgöründü Tabiat Parkı", "Çanakkale", "Merkez", 86.5, None, "CAN25", "in")
# Tekirdağ (2)
add("NatP", "Çamlıkoy Tabiat Parkı", "Tekirdağ", "Saray", 88.54, None, "TEK25", "out", ["way/706504710"])
add("NatP", "Kartaltepe Tabiat Parkı", "Tekirdağ", "Şarköy, Süleymanpaşa", 254.0, 2014, "TEK25", "in")
# Edirne (3)
add("NatP", "Gökçetepe Tabiat Parkı", "Edirne", "Keşan", 108.6, 2011, "EDI25", "in")
add("NatP", "Danişment Tabiat Parkı", "Edirne", "Keşan", 34, None, "EDI25", "in", ["way/1485270789"])
add("NatP", "Vakıf Tabiat Parkı", "Edirne", "Enez", 26.78, 2018, "EDI25", "in")
# Kırklareli (1)
add("NatP", "Kavaklımeşe Korusu Tabiat Parkı", "Kırklareli", "Merkez", 35.55, 2011, "KIR25", "out", ["way/280965711"])

# ---- nature conservation areas
add("NCA", "Beykoz Göknarlık Tabiatı Koruma Alanı", "İstanbul", "Beykoz", 46, 1987, "IST25", "in")
add("NCA", "Kasatura Körfezi Tabiatı Koruma Alanı", "Kırklareli", "Vize", 329, 1987, "KIR25", "out", ["relation/1717368"])
add("NCA", "Kazdağı Göknarı Tabiatı Koruma Alanı", "Balıkesir", "Edremit", 254.17, 1988, "BAL25", "out", ["relation/1717361"])

# ---- natural monuments (all smaller than one grid cell)
add("NM", "Subaşı Havuzlar Çınarı Tabiat Anıtı", "İstanbul", "Çatalca", 0.25, 1995, "IST25", "in")
add("NM", "Doğançay Şelalesi Tabiat Anıtı", "Sakarya", "—", None, None, "SAK25", "in")
add("NM", "Karagöl Yaylası Sarıçam Tabiat Anıtı", "Sakarya", "Taraklı", None, 2015, "SAK25", "in")
add("NM", "Ulumeşe Tabiat Anıtı", "Sakarya", "Hendek", None, None, "SAK25", "out")

# ---- wildlife development areas (the provincial reports name them only for Sakarya and, in passing, İstanbul)
add("WDA", "Acarlar Longozu (Kaynarca Acarlar Gölü) Yaban Hayatı Geliştirme Sahası", "Sakarya", "Kaynarca, Karasu", 2517, 2006, "SAK25", "in", ["way/1353138693"])
add("WDA", "Göynük Kapıormanı Yaban Hayatı Geliştirme Sahası", "Bolu, Sakarya", "Göynük, Taraklı", 21896.2, None, "SAK25", "out", ["way/1353138494"])
add("WDA", "Sarıyer Feneryolu Yaban Hayatı Geliştirme Sahası", "İstanbul", "Sarıyer", None, None, "IST24", "in", ["way/1353138502"],
    "named in the report as the area containing Marmaracık Koyu Nature Park")
add("WDA", "Çatalca Çilingoz Yaban Hayatı Geliştirme Sahası", "İstanbul", "Çatalca", None, None, "BKK2018", "in", ["relation/20216898"],
    "extends north of the analysis window")

# ---- wetlands
add("RAM", "Kuş (Manyas) Gölü", "Balıkesir", "Bandırma, Gönen, Manyas", 20400, 1994, "BAL25", "in", ["wdpa/95403"],
    "Kuşcenneti National Park lies within the wetland boundary; one joint management plan")
add("RAM", "Uluabat Gölü", "Bursa", "Karacabey, Mustafakemalpaşa, Nilüfer", None, 1998, "BUR24", "in", ["wdpa/166756", "relation/1715013"])
add("WETN", "Kocaçay Deltası Sulak Alanı", "Bursa", "Karacabey", 17022, 2018, "BUR24", "in", ["relation/16382124"])
add("WETN", "İznik Gölü Sulak Alanı", "Bursa", "İznik, Orhangazi", 61606, 2018, "BUR24", "in")
add("WETN", "Acarlar Longozu Sulak Alanı", "Sakarya", "Karasu, Kaynarca", 17528, 2019, "SAK25", "in", ["relation/16262960"])
add("WETN", "Gönen Deltası Sulak Alanı", "Balıkesir", "Bandırma, Gönen", 9770.85, 2016, "BAL25", "in")
add("WETN", "Meriç Deltası Sulak Alanı", "Edirne", "Enez, İpsala", 29046, None, "EDI25", "in", [],
    "Gala Gölü National Park, which is in the inventory, lies within it")
add("WETN", "Gökçeada Lagünü Sulak Alanı", "Çanakkale", "Gökçeada", 3491, None, "CAN25", "out")
add("WETL", "İzmit Körfezi Sulak Alanı", "Kocaeli", "İzmit", 446, 2021, "KOC24", "in")
add("WETL", "Hersek Lagünü", "Yalova", "Altınova", 167, 2016, "YAL25", "in")
add("WETL", "Melen Gölü", "Tekirdağ", "Süleymanpaşa, Şarköy", 15, 2023, "TEK25", "in")
add("WETL", "Beşgöller", "Bilecik", "Gölpazarı", 25.41, 2025, "BIL25", "in", [], "inside the window but outside the 128 district units")
add("WETL", "Çardak Lagünü", "Çanakkale", "—", None, None, "CAN25", "in", [], "also a first-degree natural site")
add("WETL", "Kumkale Deltası", "Çanakkale", "Merkez", None, None, "CAN25", "in")
add("WETL", "Suvla Tuz Gölü", "Çanakkale", "—", 4998.31, 2025, "CAN25", "in", [], "within the Gallipoli Historical Site")
add("WETL", "Kavak Deltası", "Çanakkale", "Gelibolu", 3679.66, 2025, "CAN25", "in")
add("WETL", "Şeytan Sofrası", "Balıkesir", "Ayvalık", 17, 2017, "BAL25", "out")
add("WETL", "Karakoç Deresi", "Balıkesir", "Ayvalık", 38, 2017, "BAL25", "out")
add("WETL", "Akçay Sazlıkları", "Balıkesir", "Edremit", None, 2022, "BAL25", "out")

# ---- special environmental protection areas
add("SEPA", "Marmara Denizi ve Adalar Özel Çevre Koruma Bölgesi", "seven provinces on the Sea of Marmara", "—", 1224033.02, 2021, "PD4758", "in",
    ["relation/19349776"], "area as given in the Çanakkale report for the 2024 boundary")
add("SEPA", "Saros Körfezi Özel Çevre Koruma Bölgesi", "Çanakkale, Edirne", "—", 72984.1, 2010, "BKK2010", "in", ["way/1414475936"])

# Natural sites: the reports give provincial totals or lists, not boundaries.
NATURAL_SITES = [
    ("İstanbul", None, 53801.58, "IST25", "area total only; Bosphorus, the Princes' Islands and the northern forest belt"),
    ("Kocaeli", 11, None, "KOC24", "list of 11 sites, among them Kerpe and Kefken on the Black Sea shore"),
    ("Sakarya", None, 9416.58, "SAK25", "list by site; total area"),
    ("Yalova", 6, 492.60, "YAL25", "6 sites in three protection classes"),
    ("Bursa", 80, None, "BUR24", "list of 80 registered entries"),
    ("Tekirdağ", 7, None, "TEK25", "list of 7 sites"),
    ("Edirne", 41, None, "EDI25", "counts by district and class"),
    ("Kırklareli", 15, None, "KIR25", "list of 15 sites, most of them north of the analysis window"),
    ("Çanakkale", 37, None, "CAN25", "table of 39 entries that includes the two Special Environmental Protection Areas"),
    ("Balıkesir", None, None, "BAL25", "section not filled in the report"),
    ("Bilecik", None, None, "BIL25", "not listed"),
]

NATIONAL_TOTALS_2024 = {"NP": 48, "NatP": 266, "NCA": 31, "NM": 110, "WDA": 85, "RAM": 14, "WETN": 59, "SEPA": 19, "NS": 4034}
