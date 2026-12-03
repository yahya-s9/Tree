# Builds data/muslim-share.geojson: Natural Earth 1:50m countries with the approximate Muslim share of each
# population (mostly Pew Research Center estimates, rounded). Run: python3 -I muslim.py ne50.geojson out.geojson
import json, sys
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
# Palestine (Israel + the West Bank and Gaza) is drawn as one land: about 1.8 of 9.9 million and 5.4 of 5.5 million.
PALESTINE = round((9.9 * 0.18 + 5.5 * 0.98) / 15.4 * 100)
r = lambda c: [r(x) for x in c] if isinstance(c[0], list) else [round(c[0], 2), round(c[1], 2)]
src = json.load(open(sys.argv[1])); out = []; pal = []
for f in src["features"]:
    a, g = f["properties"]["ADM0_A3"], f["geometry"]
    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    if a in ("ISR", "PSX"): pal += polys; continue
    if a not in P: continue
    out.append({"type": "Feature", "properties": {"n": f["properties"]["NAME_EN"], "p": P[a]},
                "geometry": {"type": "MultiPolygon", "coordinates": r(polys)}})
out.append({"type": "Feature", "properties": {"n": "Palestine", "p": PALESTINE}, "geometry": {"type": "MultiPolygon", "coordinates": r(pal)}})
json.dump({"type": "FeatureCollection", "features": out}, open(sys.argv[2], "w"), separators=(",", ":"), ensure_ascii=False)
print(len(out), "countries; Palestine", PALESTINE, "%; missing:", sorted(set(f["properties"]["ADM0_A3"] for f in src["features"]) - set(P) - {"ISR","PSX"}))
