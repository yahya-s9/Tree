# Builds data/muslim-share.geojson: Natural Earth 1:10m states and provinces (admin-1), each shaded by the approximate
# share of its population that is Muslim. Where a country has regional figures below (censuses and surveys, noted per
# country) they are used; elsewhere every region gets the country's overall figure (mostly Pew Research Center
# estimates). All numbers are rounded and approximate. Israel and the West Bank and Gaza are one "Palestine", shaded with
# the share of their combined population.
#   python3 -I build-muslim-share.py ne_10m_admin_1_states_provinces.geojson muslim-share.geojson
import json, sys
sys.path.insert(0, __import__("os").path.dirname(__file__))
from simplify_shapes import simplify_feature

# Whole countries (mostly Pew Research Center).
P = {"AFG":99.7,"ALB":59,"DZA":99,"AGO":0.2,"ARG":1,"ARM":0.1,"AUS":3.2,"AUT":8,"AZE":97,"BHR":70,"BGD":91,"BLR":0.2,
"BEL":7.6,"BLZ":0.1,"BEN":28,"BTN":0.2,"BOL":0.1,"BIH":51,"BWA":0.4,"BRA":0.1,"BRN":79,"BGR":10,"BFA":64,"BDI":3,
"KHM":2,"CMR":24,"CAN":4.9,"CAF":9,"TCD":55,"CHL":0.1,"CHN":1.8,"COL":0.1,"COD":1.5,"COG":1.2,"CRI":0.1,"CIV":42,
"HRV":1.5,"CUB":0.1,"CYP":2,"CYN":97,"CZE":0.1,"DNK":5,"DJI":97,"DOM":0.1,"ECU":0.1,"EGY":90,"SLV":0.1,"GNQ":4,
"ERI":37,"EST":0.2,"ETH":34,"FJI":6,"FIN":1.5,"FRA":8.8,"GAB":11,"GMB":96,"GEO":10,"DEU":6.1,"GHA":20,"GRC":5.7,
"GTM":0.1,"GIN":85,"GNB":46,"GUY":6.4,"HTI":0.1,"HND":0.1,"HUN":0.4,"ISL":0.2,"IND":14.2,"IDN":87,"IRN":99.4,
"IRQ":99,"IRL":1.6,"ITA":4.8,"JAM":0.1,"JPN":0.2,"JOR":97,"KAZ":69,"KEN":11,"PRK":0,"KOR":0.2,"KWT":74,"KGZ":90,
"LAO":0.1,"LVA":0.1,"LBN":61,"LSO":0.1,"LBR":12,"LBY":97,"LTU":0.1,"LUX":3.2,"MKD":33,"MDG":3,"MWI":13,"MYS":64,
"MLI":95,"MRT":99,"MEX":0.1,"MDA":0.1,"MNG":3,"MNE":19,"MAR":99,"MOZ":18,"MMR":4,"NAM":0.4,"NPL":5,"NLD":5,
"NZL":1.3,"NIC":0.1,"NER":98,"NGA":49,"NOR":5.7,"OMN":86,"PAK":96.5,"PAN":0.7,"PNG":0.1,"PRY":0.1,"PER":0.1,
"PHL":6,"POL":0.1,"PRT":0.6,"QAT":66,"ROU":0.3,"RUS":10,"RWA":2,"SAU":97,"SEN":96,"SRB":3.1,"SLE":78,"SVK":0.1,
"SVN":3.8,"SLB":0.1,"SOM":99.8,"SOL":99.8,"ZAF":1.6,"SDS":6,"ESP":4,"LKA":9.7,"SDN":91,"SUR":14,"SWZ":0.2,
"SWE":8,"CHE":5.5,"SYR":93,"TWN":0.3,"TJK":97,"TZA":35,"THA":5.4,"TLS":0.2,"TGO":20,"TTO":5,"TUN":99.5,"TUR":98,
"TKM":93,"UGA":14,"UKR":0.9,"ARE":76,"GBR":6.5,"USA":1.1,"URY":0.1,"UZB":96.5,"VUT":0.1,"VEN":0.3,"VNM":0.2,
"YEM":99,"ZMB":0.5,"ZWE":0.9,"SAH":99.9,"KOS":96,"GRL":0.1,"NCL":2.8,"PRI":0.1,"BHS":0.1,"COM":98,"MDV":100,
"MUS":17,"SGP":15,"KAS":30,"BRB":0.1,"CPV":0.1,"MLT":1.1,"HKG":4,"SYC":1.1,"STP":0.1,"FRO":0.1,"AND":1,"LIE":5.4,
"MCO":0.5,"SMR":0.1,"ATF":0,"FLK":0}

# Regions, by ISO 3166-2 code (or by name where Natural Earth repeats a code).
R = {
# India, 2011 census (Ladakh: Kargil and Leh together; Telangana and Andhra Pradesh split from the joint figure).
"IN-LA":46,"IN-AR":1.9,"IN-SK":1.6,"IN-WB":27,"IN-AS":34.2,"IN-UT":13.9,"IN-NL":2.5,"IN-MN":8.4,"IN-MZ":1.4,"IN-TR":8.6,
"IN-ML":4.4,"IN-PB":1.9,"IN-RJ":9.1,"IN-GJ":9.7,"IN-HP":2.2,"IN-JK":68.3,"IN-BR":16.9,"IN-UP":19.3,"IN-AP":7.3,"IN-OR":2.2,
"IN-DH":5,"IN-MH":11.5,"IN-GA":8.3,"IN-KA":12.9,"IN-KL":26.6,"IN-PY":6.1,"IN-TN":5.9,"IN-LD":96.6,"IN-AN":8.5,"IN-JH":14.5,
"IN-DL":12.9,"IN-CH":4.9,"IN-MP":6.6,"IN-CT":2,"IN-HR":7,"IN-TG":12.7,
# Pakistan, 2017 census.
"PK-GB":99.6,"PK-KP":99.4,"PK-TA":99.6,"PK-BA":98.6,"PK-PB":97.8,"PK-SD":90.1,"PK-JK":99.5,"PK-IS":95.4,
# Nigeria: no religion census; rough estimates from survey data (DHS) and the states' make-up.
"NG-SO":99,"NG-ZA":98,"NG-KT":98,"NG-KN":98,"NG-JI":99,"NG-YO":97,"NG-BO":90,"NG-KE":90,"NG-BA":85,"NG-GO":75,"NG-NI":80,
"NG-KD":55,"NG-KW":65,"NG-AD":55,"NG-TA":35,"NG-PL":25,"NG-NA":50,"NG-FC":40,"NG-BE":5,"NG-KO":45,"NG-OY":60,"NG-OS":60,
"NG-OG":55,"NG-LA":45,"NG-EK":15,"NG-ON":25,"NG-ED":8,"NG-DE":3,"NG-AN":1,"NG-EN":1,"NG-EB":1,"NG-IM":1,"NG-AB":1,"NG-RI":2,
"NG-BY":1,"NG-AK":1,"NG-CR":2,
# China, from the 2010 census's ethnic groups (Hui, Uyghur, Kazakh and others).
"CN-XJ":58,"CN-NX":34,"CN-QH":16,"CN-GS":9,"CN-YN":1.5,"CN-XZ":0.4,"CN-NM":1,"CN-HE":0.8,"CN-TJ":1.5,"CN-BJ":1.8,"CN-HA":1,
"CN-SD":0.6,"CN-LN":0.6,"CN-HL":0.3,"CN-JL":0.5,"CN-SN":0.4,"CN-AH":0.5,"CN-GZ":0.4,
# Russia: Sreda "Arena" survey (2012) and the 2010 census's ethnic groups.
"RU-CE":96,"RU-IN":98,"RU-DA":94,"RU-KB":70,"RU-KC":64,"RU-AD":25,"RU-SE":30,"RU-TA":54,"RU-BA":55,"RU-ORE":15,"RU-AST":25,
"RU-KHM":10,"RU-YAN":13,"RU-TYU":10,"RU-CHE":7,"RU-ULY":15,"RU-PNZ":7,"RU-SAM":7,"RU-PER":7,"RU-UD":8,"RU-ME":6,"RU-CU":5,
"RU-MOW":4,"RU-MOS":2,"RU-SPE":2,"UA-43":12,"UA-40":1,"RU-STA":8,"RU-KL":1,"RU-VGG":3,"RU-SAR":6,"RU-KGN":5,"RU-OMS":3,
"RU-NVS":1,"RU-TOM":2,"RU-SVE":3,"RU-KIR":2,"RU-NIZ":2,"RU-KDA":1,"RU-ROS":1,
# Ethiopia, 2007 census.
"ET-SO":98.4,"ET-AF":95.3,"ET-HA":69,"ET-DD":70.9,"ET-OR":47.5,"ET-BE":45.4,"ET-AA":12.7,"ET-AM":17.2,"ET-SN":14.1,"ET-TI":4,"ET-GA":4.9,
# Kenya, 2019 census, by former province.
"KE-500":95,"KE-300":38,"KE-110":6,"KE-400":8,"KE-700":4,"KE-200":1,"KE-600":1.5,"KE-800":2,
# Tanzania: no religion census; rough estimates (Zanzibar nearly all Muslim, the coast mostly).
"TZ-11":99,"TZ-07":99,"TZ-15":97,"TZ-10":99,"TZ-06":99,"TZ-19":70,"TZ-02":45,"TZ-25":60,"TZ-12":70,"TZ-17":70,"TZ-16":45,
"TZ-03":30,"TZ-08":40,"TZ-24":40,"TZ-23":40,"TZ-21":30,"TZ-09":15,"TZ-01":20,"TZ-26":25,"TZ-05":15,"TZ-18":10,"TZ-13":5,
"TZ-22":15,"TZ-30":10,"TZ-27":10,"TZ-14":10,"TZ-29":5,"TZ-04":10,"TZ-20":10,"TZ-28":15,
# Indonesia, 2010 census.
"ID-AC":98.2,"ID-SB":98,"ID-JB":97,"ID-BT":94.8,"ID-JT":96.7,"ID-JI":96.4,"ID-YO":91.9,"ID-JK":85.4,"ID-LA":95.9,"ID-SS":96,
"ID-JA":95.4,"ID-BE":97.3,"ID-RI":87,"ID-KR":77.5,"ID-BB":89.3,"ID-SU":66,"ID-NB":96.8,"ID-KS":96.7,"ID-KT":74.3,"ID-KI":85.4,
"ID-KB":59.2,"ID-GO":96.6,"ID-SN":89.6,"ID-SG":95.2,"ID-ST":77.7,"ID-SR":83,"ID-SA":30.9,"ID-MA":50.6,"ID-MU":74.2,"ID-BA":13.4,
"ID-NT":9.1,"ID-PA":15.9,"ID-PB":38.4,
# Malaysia, 2010 census.
"MY-11":96.9,"MY-03":95.2,"MY-09":87.9,"MY-02":77.2,"MY-06":74.9,"MY-08":55.3,"MY-01":58.2,"MY-04":66.1,"MY-05":60.3,
"MY-10":57.9,"MY-07":44.6,"MY-14":46.4,"MY-16":97.4,"MY-15":76,"MY-12":65.4,"MY-13":32.2,
# Sri Lanka, 2012 census, by district.
"LK-52":43.6,"LK-53":42.1,"LK-51":25.5,"LK-62":19.3,"LK-43":16.6,"LK-21":14,"LK-11":11.8,"LK-61":7,"LK-13":9.4,"LK-12":4,
"LK-22":9.1,"LK-71":8.2,"LK-81":5.6,"LK-92":7.1,"LK-72":7.4,"LK-44":6.8,"LK-31":3.7,"LK-32":2.3,"LK-33":2.6,"LK-91":2.2,
"LK-23":2.6,"LK-82":2,"LK-41":0.4,"LK-42":0.6,"LK-45":2.8,
# Thailand: the Malay Muslim south and the Andaman coast (National Statistical Office estimates).
"TH-94":88,"TH-95":76,"TH-96":82,"TH-91":76,"TH-90":30,"TH-81":35,"TH-82":25,"TH-92":15,"TH-83":12,"TH-10":4.5,"TH-12":3,
"TH-13":4,"TH-24":4,"TH-80":7,"TH-93":10,"TH-85":5,"TH-84":3,
# Myanmar, 2014 census (Rakhine including the estimated uncounted Rohingya).
"MM-16":35,"MM-06":3,"MM-04":3,"MM-15":5.8,"MM-13":4.6,"MM-05":3.4,"MM-02":1,"MM-07":1.4,"MM-03":0.3,"MM-01":0.8,"MM-17":0.5,
"MM-11":1.6,"MM-12":0.8,"MM-14":0.1,
# Ghana, 2021 census (by the former ten regions).
"GH-NP":60,"GH-UW":50,"GH-UE":30,"GH-AA":15,"GH-AH":15,"GH-BA":20,"GH-TV":8,"GH-WP":10,"GH-CP":8,"GH-EP":7,
# Cameroon, Cote d'Ivoire, Benin, Togo, Chad, Mozambique, Malawi, Eritrea: censuses where they exist, else estimates.
"CM-EN":55,"CM-NO":55,"CM-AD":75,"CM-OU":25,"CM-CE":10,"CM-LT":10,"CM-ES":15,"CM-NW":5,"CM-SW":5,"CM-SU":2,
"CI-10":90,"CI-03":70,"CI-14":85,"CI-17":80,"CI-08":50,"CI-04":50,"CI-01":40,"CI-02":45,"CI-12":45,"CI-09":40,"CI-13":40,
"CI-05":35,"CI-11":20,"CI-07":20,"CI-16":25,"CI-15":30,"CI-18":35,"CI-06":30,"CI-19":25,
"BJ-AL":81,"BJ-BO":58,"BJ-DO":64,"BJ-AK":25,"BJ-CO":18,"BJ-PL":18,"BJ-ZO":5,"BJ-OU":13,"BJ-AQ":6,"BJ-LI":11,"BJ-MO":6,"BJ-KO":5,
"TG-C":50,"TG-K":25,"TG-S":25,"TG-P":10,"TG-M":10,
"TD-LO":5,"TD-LR":10,"TD-MA":10,"TD-MC":15,"TD-TA":10,"TD-ME":15,"TD-MO":15,"TD-LC":99,"TD-KA":99,"TD-BG":99,"TD-BO":99,
"TD-X01~":99,"TD-TI":99,"TD-OD":99,"TD-WF":99,"TD-SI":98,"TD-BA":99,"TD-GR":85,"TD-SA":90,"TD-HL":95,"TD-CB":80,"TD-ND":70,
"MZ-A":61,"MZ-P":58,"MZ-N":42,"MZ-Q":15,"MZ-T":3,"MZ-B":3,"MZ-S":5,"MZ-I":5,"MZ-G":1,"MZ-L":3,
"MW-MG":75,"MW-MH":60,"MW-BA":30,"MW-ZO":30,"MW-NK":40,"MW-SA":35,"MW-BL":15,"MW-LI":10,"MW-CR":15,"MW-MU":8,"MW-PH":10,
"MW-DE":10,"MW-NU":8,"MW-LK":5,"MW-TH":5,"MW-DO":5,"MW-NI":5,"MW-MC":3,"MW-KS":3,"MW-MZ":2,"MW-NB":3,"MW-RU":1,"MW-CT":1,
"MW-NS":5,"MW-CK":5,"MW-MW":5,"MW-NE":5,
"ER-DK":90,"ER-SK":75,"ER-GB":70,"ER-AN":65,"ER-MA":10,"ER-DU":5,
# Lebanon: no census since 1932; common estimates by governorate.
"LB-AS":75,"LB-JA":80,"LB-NA":85,"LB-BI":70,"LB-BA":60,"LB-JL":35,
# Sudan: the Nuba Mountains and Blue Nile have large Christian and traditional minorities.
"SD-KS":75,"SD-NB":80,
# Nepal, 2021 census (by the former zones).
"NP-NA":12,"NP-JA":9,"NP-SA":8,"NP-LU":8,"NP-BH":6,"NP-ME":2,"NP-KO":4,"NP-RA":2,"NP-MA":0.5,"NP-SE":0.5,"NP-KA":0.2,
"NP-DH":0.5,"NP-GA":1,"NP-BA":0.5,
# Europe: Bulgaria 2021 census; Georgia 2014; Montenegro 2011; Serbia 2011; Austria, Belgium, Switzerland, Germany,
# Spain: official surveys and estimates.
"BG-09":59,"BG-17":47,"BG-25":35,"BG-27":29,"BG-19":33,"BG-21":22,"BG-08":15,"BG-01":9,"BG-18":8,"BG-02":10,"BG-26":9,
"BG-13":9,"BG-11":7,"BG-03":6,"BG-15":4,"BG-04":5,"BG-20":6,"BG-28":2,"BG-24":3,"BG-16":3,"BG-23":0.5,"BG-22":0.5,
"BG-14":0.2,"BG-10":0.3,"BG-12":1,"BG-05":0.5,"BG-06":0.5,"BG-07":2,
"GE-AJ":39.8,"GE-KK":41.5,"GE-KA":9.5,"GE-SJ":4,"GE-TB":2.7,"GE-AB":16,"GE-SZ":0.2,"GE-SK":1,"GE-RL":0.1,"GE-MM":3,"GE-GU":2,"GE-IM":0.2,
"ME-17":96,"ME-13":80,"ME-20":72,"ME-04":46,"ME-03":37,"ME-02":30,"ME-14":24,"ME-16":12,"ME-08":2,"ME-10":1,"ME-19":4,"ME-05":3,
"ME-12":2,"ME-01":0.5,"ME-09":1,"ME-11":1,"ME-06":0.5,"ME-07":1,"ME-21":0.5,"ME-15":0.3,"ME-18":0.3,
"RS-18":35,"RS-16":9,"RS-24":30,"RS-00":1.5,
"AT-9":14.8,"AT-8":10,"AT-4":8,"AT-3":5,"AT-5":7,"AT-7":7,"AT-2":4,"AT-6":4,"AT-1":3,
"BE-BRU":24,"BE-VAN":8,"BE-WLG":6,"BE-VLI":7,"BE-WHT":5,"BE-VOV":5,"BE-VBR":3,"BE-WNA":3,"BE-VWV":2,"BE-WBR":3,"BE-WLX":2,
"CH-BS":7,"CH-ZH":6,"CH-GE":6,"CH-VD":5,"CH-TG":7,"CH-SG":7,"CH-AG":7,"CH-SO":7,"CH-BL":6,"CH-SH":7,"CH-GL":9,"CH-LU":6,
"CH-BE":5,"CH-TI":2,
"DE-HB":10,"DE-HH":8,"DE-BE":9,"DE-HE":9,"DE-NW":8,"DE-BW":8,"DE-BY":5,"DE-RP":5,"DE-SL":5,"DE-NI":4,"DE-SH":3,"DE-SN":1,
"DE-BB":1,"DE-MV":1,"DE-ST":1,"DE-TH":1,
"ES-CE":45,"ES-ML":52,"ES-B":7,"ES-GI":9,"ES-L":8,"ES-T":7,"ES-MU":7,"ES-AL":9,"ES-M":4.5,
"UA-43":12,
# Kazakhstan, 2021 census.
"KZ-KZY":95,"KZ-YUZ":90,"KZ-ZHA":80,"KZ-MAN":90,"KZ-ATY":92,"KZ-AKT":78,"KZ-ZAP":70,"KZ-AST":70,"KZ-KAR":45,"KZ-VOS":50,
"KZ-PAV":45,"KZ-AKM":45,"KZ-KUS":35,"KZ-SEV":30,
# Canada 2021 census; Australia 2021 census; United States (US Religion Census 2020 and Pew).
"CA-ON":6.7,"CA-QC":5.1,"CA-AB":5.4,"CA-BC":2.2,"CA-MB":2.1,"CA-SK":1.8,"CA-NS":1.5,"CA-NB":0.9,"CA-NL":0.5,"CA-PE":0.6,
"CA-YT":0.3,"CA-NT":0.9,"CA-NU":0.1,
"AU-NSW":4.3,"AU-VIC":4.2,"AU-QLD":1.4,"AU-WA":2.8,"AU-SA":2.3,"AU-TAS":0.7,"AU-ACT":2.6,"AU-NT":1.3,
"US-NY":3.5,"US-NJ":3.5,"US-MI":3,"US-IL":2.8,"US-VA":2.5,"US-MD":2.5,"US-DC":2.5,"US-MN":2.4,"US-TX":1.7,"US-CA":1.3,
"US-PA":1.4,"US-GA":1.5,"US-OH":1.2,"US-MA":1.3,"US-FL":1,"US-NC":1,"US-CT":1.1,"US-DE":1.2,"US-WA":1,"US-AZ":1,
}
# By name, where the code is shared or missing.
N = {
"KZ": {"Almaty": 72, "Almaty City": 60},
"BIH": {"Una-Sana": 88, "Tuzla": 88, "Zenica-Doboj": 82, "Sarajevo": 84, "Bosnian Podrinje": 92, "Central Bosnia": 55,
        "Herzegovina-Neretva": 40, "West Bosnia": 10, "West Herzegovina": 0.5, "Posavina": 20, "Brčko Distrikt": 42,
        "Banja Luka": 4, "Doboj": 12, "Bijeljina": 10, "Vlasenica": 15, "Sarajevo-romanija": 5, "Foča": 6, "Trebinje": 3},
# Philippines, 2020 census, by province.
"PHL": {"Sulu": 99, "Tawi-Tawi": 98, "Lanao del Sur": 96, "Maguindanao": 90, "Basilan": 70, "Cotabato": 23,
        "Sultan Kudarat": 40, "Lanao del Norte": 25, "Iligan": 12, "Zamboanga": 20, "Zamboanga Sibugay": 15,
        "Zamboanga del Sur": 10, "Zamboanga del Norte": 8, "Sarangani": 15, "General Santos": 8, "Palawan": 5,
        "Davao del Sur": 3, "Davao": 3, "South Cotabato": 4, "Cotabato City": 90},
# United Kingdom, 2021 census: regions, and the local authorities with the largest shares.
"GBR": {"Tower Hamlets": 40, "Newham": 35, "Redbridge": 31, "Blackburn with Darwen": 35, "Bradford": 30, "Birmingham": 30,
        "Luton": 33, "Slough": 29, "Waltham Forest": 22, "Brent": 21, "Hounslow": 19, "Ealing": 18, "Enfield": 19,
        "Barking and Dagenham": 24, "Harrow": 16, "Hackney": 13, "Westminster": 20, "Kensington and Chelsea": 13,
        "Camden": 16, "Haringey": 13, "Hillingdon": 15, "Leicester": 24, "Manchester": 22, "Kirklees": 19, "Oldham": 24,
        "Bolton": 22, "Rochdale": 20, "Pendle": 25, "Hyndburn": 17, "Sandwell": 17, "Walsall": 13, "Wolverhampton": 11,
        "Leeds": 7, "Sheffield": 8, "Bristol": 7, "Nottingham": 12, "Derby": 10, "Peterborough": 11, "Calderdale": 10},
}
REGION_GBR = {"Greater London": 15, "West Midlands": 9.6, "Yorkshire and the Humber": 8, "North West": 8.1, "Eastern": 4.4,
  "East": 4.4, "East Midlands": 5.6, "South East": 3.4, "South West": 1.4, "South Western": 2.2, "North East": 3.1,
  "North Eastern": 2.2, "East Wales": 2.2, "West Wales and the Valleys": 2.2, "Highlands and Islands": 0.5,
  "Northern Ireland": 0.1}
PALESTINE = round((9.9 * 0.18 + 5.5 * 0.98) / 15.4 * 100)

src = json.load(open(sys.argv[1])); out = []; pal = []; seen = set()
for f in src["features"]:
    pr, a = f["properties"], f["properties"]["adm0_a3"]
    g = simplify_feature(f["geometry"])
    if not g: continue
    if a in ("ISR", "PSX"): pal += g; continue
    code, name = pr.get("iso_3166_2"), pr.get("name")
    v = N.get(a, {}).get(name)
    if v is None and a == "KAZ": v = N["KZ"].get(name)
    if v is None and a == "GBR": v = REGION_GBR.get(pr.get("region"))
    if v is None: v = R.get(code)
    if v is None and a == "USA": v = 0.4   # the states not listed above: well under 1% (US Religion Census 2020)
    if v is None: v = P.get(a)
    if v is None: continue
    seen.add(code)
    out.append({"type": "Feature", "properties": {"n": name, "p": v}, "geometry": {"type": "MultiPolygon", "coordinates": g}})
out.append({"type": "Feature", "properties": {"n": "Palestine", "p": PALESTINE}, "geometry": {"type": "MultiPolygon", "coordinates": pal}})
json.dump({"type": "FeatureCollection", "features": out}, open(sys.argv[2], "w"), separators=(",", ":"), ensure_ascii=False)
print(len(out), "regions; unused region codes:", sorted(set(R) - seen))
