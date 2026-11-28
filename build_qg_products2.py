#!/usr/bin/env python3
"""Build batch 2 of QG on-demand products (approved by Rey 2026-11-28).
Data verified on qgold.com 2026-11-28 (browser research). Price = 2x cost, was = MSRP.
Inserts into index.html PRODUCTS and prints the store-checkout CATALOG entries.
"""
import json, subprocess

# sku, brand, nameEN, nameES, cost, msrp, specEN, specES
P = [
 # Chains
 ("8231-22","Leslie's","Miami Cuban Chain 9.3mm — 22 in, 10K yellow gold","Cadena Miami Cuban 9.3mm — 22 in, oro amarillo 10K",3789.75,11369.25,"Semi-solid Miami Cuban chain, 9.3mm wide, 22 inches, in 10K yellow gold","Cadena Miami Cuban semi-sólida, 9.3mm de ancho, 22 pulgadas, en oro amarillo de 10K"),
 ("5367-24","Leslie's","Flat Cuban Chain 5.9mm — 24 in, 10K yellow gold","Cadena Cubana Plana 5.9mm — 24 in, oro amarillo 10K",1554.82,4664.46,"Lightweight flat Cuban chain, 5.9mm wide, 24 inches, in 10K yellow gold","Cadena cubana plana ligera, 5.9mm de ancho, 24 pulgadas, en oro amarillo de 10K"),
 ("WBC154-22","Señor Rey","Miami Cuban Chain 6mm — 22 in, 14K white gold","Cadena Miami Cuban 6mm — 22 in, oro blanco 14K",2255.89,6567.67,"Semi-solid Miami Cuban chain, 6mm wide, 22 inches, in 14K white gold","Cadena Miami Cuban semi-sólida, 6mm de ancho, 22 pulgadas, en oro blanco de 14K"),
 ("7305-22","Leslie's","Miami Cuban Chain 3.5mm — 22 in, 14K yellow gold","Cadena Miami Cuban 3.5mm — 22 in, oro amarillo 14K",2190.27,6404.75,"Solid Miami Cuban chain, 3.5mm wide, 22 inches, in 14K yellow gold","Cadena Miami Cuban sólida, 3.5mm de ancho, 22 pulgadas, en oro amarillo de 14K"),
 ("644-20","Leslie's","Flat Figaro Chain 4mm — 20 in, 14K yellow gold","Cadena Fígaro Plana 4mm — 20 in, oro amarillo 14K",1206.40,3527.80,"Flat Figaro chain, 4mm wide, 20 inches, in 14K yellow gold","Cadena fígaro plana, 4mm de ancho, 20 pulgadas, en oro amarillo de 14K"),
 ("5380-18","Leslie's","Figaro Chain 2.5mm — 18 in, 10K yellow gold","Cadena Fígaro 2.5mm — 18 in, oro amarillo 10K",153.07,446.93,"Semi-solid Figaro chain, 2.5mm wide, 18 inches, in 10K yellow gold","Cadena fígaro semi-sólida, 2.5mm de ancho, 18 pulgadas, en oro amarillo de 10K"),
 ("5380-16","Leslie's","Figaro Chain 2.5mm — 16 in, 10K yellow gold","Cadena Fígaro 2.5mm — 16 in, oro amarillo 10K",138.70,404.96,"Semi-solid Figaro chain, 2.5mm wide, 16 inches, in 10K yellow gold","Cadena fígaro semi-sólida, 2.5mm de ancho, 16 pulgadas, en oro amarillo de 10K"),
 ("5383-24","Leslie's","Miami Cuban Chain 6mm — 24 in, 10K yellow gold","Cadena Miami Cuban 6mm — 24 in, oro amarillo 10K",1688.03,4927.05,"Semi-solid Miami Cuban chain, 6mm wide, 24 inches, in 10K yellow gold","Cadena Miami Cuban semi-sólida, 6mm de ancho, 24 pulgadas, en oro amarillo de 10K"),
 ("7308-24","Leslie's","Miami Cuban Chain 5mm — 24 in, 14K yellow gold","Cadena Miami Cuban 5mm — 24 in, oro amarillo 14K",5515.63,16128.71,"Solid Miami Cuban chain, 5mm wide, 24 inches, in 14K yellow gold","Cadena Miami Cuban sólida, 5mm de ancho, 24 pulgadas, en oro amarillo de 14K"),
 ("7306-24","Leslie's","Miami Cuban Chain 4.25mm — 24 in, 14K yellow gold","Cadena Miami Cuban 4.25mm — 24 in, oro amarillo 14K",3497.54,10227.44,"Solid Miami Cuban chain, 4.25mm wide, 24 inches, in 14K yellow gold","Cadena Miami Cuban sólida, 4.25mm de ancho, 24 pulgadas, en oro amarillo de 14K"),
 # Bracelets
 ("5383-8","Leslie's","Miami Cuban Bracelet 6mm — 8 in, 10K yellow gold","Pulsera Miami Cuban 6mm — 8 in, oro amarillo 10K",621.90,1807.93,"Semi-solid Miami Cuban link bracelet, 6mm wide, 8 inches, in 10K yellow gold","Pulsera Miami Cuban semi-sólida, 6mm de ancho, 8 pulgadas, en oro amarillo de 10K"),
 ("7311-8.5","Leslie's","Miami Cuban Bracelet 6.75mm — 8.5 in, 14K yellow gold","Pulsera Miami Cuban 6.75mm — 8.5 in, oro amarillo 14K",3192.21,9576.63,"Solid Miami Cuban link bracelet, 6.75mm wide, 8.5 inches, in 14K yellow gold","Pulsera Miami Cuban sólida, 6.75mm de ancho, 8.5 pulgadas, en oro amarillo de 14K"),
 ("WBC154-8","Señor Rey","Miami Cuban Bracelet 6mm — 8 in, 14K white gold","Pulsera Miami Cuban 6mm — 8 in, oro blanco 14K",919.74,2659.23,"Semi-solid Miami Cuban link bracelet, 6mm wide, 8 inches, in 14K white gold","Pulsera Miami Cuban semi-sólida, 6mm de ancho, 8 pulgadas, en oro blanco de 14K"),
 ("7326-8","Leslie's","Miami Cuban Bracelet 9.3mm — 8 in, 14K yellow gold","Pulsera Miami Cuban 9.3mm — 8 in, oro amarillo 14K",2212.15,6636.45,"Semi-solid Miami Cuban link bracelet, 9.3mm wide, 8 inches, in 14K yellow gold","Pulsera Miami Cuban semi-sólida, 9.3mm de ancho, 8 pulgadas, en oro amarillo de 14K"),
 ("7308-8","Leslie's","Miami Cuban Bracelet 5mm — 8 in, 14K yellow gold","Pulsera Miami Cuban 5mm — 8 in, oro amarillo 14K",1737.70,5081.36,"Solid Miami Cuban link bracelet, 5mm wide, 8 inches, in 14K yellow gold","Pulsera Miami Cuban sólida, 5mm de ancho, 8 pulgadas, en oro amarillo de 14K"),
 ("7325-8","Leslie's","Miami Cuban Bracelet 7.3mm — 8 in, 14K yellow gold","Pulsera Miami Cuban 7.3mm — 8 in, oro amarillo 14K",1426.63,4161.53,"Semi-solid Miami Cuban link bracelet, 7.3mm wide, 8 inches, in 14K yellow gold","Pulsera Miami Cuban semi-sólida, 7.3mm de ancho, 8 pulgadas, en oro amarillo de 14K"),
 ("7324-8","Leslie's","Miami Cuban Bracelet 6.75mm — 8 in, 14K yellow gold","Pulsera Miami Cuban 6.75mm — 8 in, oro amarillo 14K",1095.67,3196.07,"Semi-solid Miami Cuban link bracelet, 6.75mm wide, 8 inches, in 14K yellow gold","Pulsera Miami Cuban semi-sólida, 6.75mm de ancho, 8 pulgadas, en oro amarillo de 14K"),
 ("7323-8","Leslie's","Miami Cuban Bracelet 6mm — 8 in, 14K yellow gold","Pulsera Miami Cuban 6mm — 8 in, oro amarillo 14K",922.32,2690.16,"Semi-solid Miami Cuban link bracelet, 6mm wide, 8 inches, in 14K yellow gold","Pulsera Miami Cuban semi-sólida, 6mm de ancho, 8 pulgadas, en oro amarillo de 14K"),
 # Hoops
 ("10ER249","Señor Rey","Squared Hoop Earrings 15 x 12mm — 10K yellow gold","Argollas Cuadradas 15 x 12mm — oro amarillo 10K",39.67,113.05,"Pair of hollow squared hoop earrings, 15 x 12mm, in 10K yellow gold","Par de argollas cuadradas huecas, 15 x 12mm, en oro amarillo de 10K"),
 ("TL1183","Señor Rey","Twisted Hoop Earrings — 14K yellow gold","Argollas Retorcidas — oro amarillo 14K",43.91,123.81,"Pair of polished scalloped twisted hollow hoop earrings, about 11mm, in 14K yellow gold","Par de argollas huecas retorcidas pulidas, unos 11mm, en oro amarillo de 14K"),
 ("10ER252","Señor Rey","Hoop Earrings 15 x 12mm — 10K yellow gold","Argollas 15 x 12mm — oro amarillo 10K",40.55,115.55,"Pair of hollow hoop earrings, 15 x 12mm, in 10K yellow gold","Par de argollas huecas, 15 x 12mm, en oro amarillo de 10K"),
 ("TL678","Señor Rey","Twisted Hoop Earrings Diamond-Cut 20mm — 14K two-tone gold","Argollas Retorcidas Diamond-Cut 20mm — oro 14K dos tonos",126.53,356.99,"Pair of diamond-cut twisted hoop earrings, 20mm, in 14K yellow and white gold","Par de argollas retorcidas con corte diamante, 20mm, en oro amarillo y blanco de 14K"),
 ("TL637","Señor Rey","Hoop Earrings Diamond-Cut 20mm — 14K three-tone gold","Argollas Diamond-Cut 20mm — oro 14K tres tonos",89.04,251.34,"Pair of diamond-cut hoop earrings, 20mm, in 14K yellow, white and rose gold","Par de argollas con corte diamante, 20mm, en oro amarillo, blanco y rosa de 14K"),
 ("TF2004SET","Señor Rey","Endless Hoop Earrings Set — 3 pairs 10/12/14mm, 14K yellow gold","Set de Argollas Endless — 3 pares 10/12/14mm, oro amarillo 14K",111.08,333.24,"Set of 3 pairs of polished endless tube hoop earrings, 10, 12 and 14mm, in 14K yellow gold","Set de 3 pares de argollas endless pulidas, 10, 12 y 14mm, en oro amarillo de 14K"),
 ("SE2579","Señor Rey","Hinged Hoop Earrings — 14K yellow gold","Argollas con Bisagra — oro amarillo 14K",73.29,208.57,"Pair of polished hinged hoop earrings, about 9.5mm, in 14K yellow gold","Par de argollas pulidas con bisagra, unos 9.5mm, en oro amarillo de 14K"),
 ("TL658","Señor Rey","Hoop Earrings Diamond-Cut 19mm — 14K yellow gold with white rhodium","Argollas Diamond-Cut 19mm — oro amarillo 14K con rodio blanco",113.31,267.66,"Pair of diamond-cut hoop earrings with white rhodium, 19mm, in 14K yellow gold","Par de argollas con corte diamante y rodio blanco, 19mm, en oro amarillo de 14K"),
 # Pendants
 ("K4715","Señor Rey","Our Lady of Guadalupe Pendant — 14K two-tone gold","Colgante Virgen de Guadalupe — oro 14K dos tonos",91.16,273.48,"Our Lady of Guadalupe pendant, 23mm, in 14K two-tone gold","Colgante de la Virgen de Guadalupe, 23mm, en oro de 14K dos tonos"),
 ("10C1045","Señor Rey","Our Lady of Guadalupe Pendant — 10K two-tone gold","Colgante Virgen de Guadalupe — oro 10K dos tonos",74.36,223.08,"Oval Our Lady of Guadalupe pendant with scalloped border and white rhodium, 22mm, in 10K two-tone gold","Colgante ovalado de la Virgen de Guadalupe con borde ondulado y rodio blanco, 22mm, en oro de 10K dos tonos"),
 ("YC1379","Señor Rey","Our Lady of Guadalupe Pendant with CZ — 14K two-tone gold","Colgante Virgen de Guadalupe con CZ — oro 14K dos tonos",94.46,266.74,"Oval Our Lady of Guadalupe pendant with cubic zirconia, in 14K two-tone gold","Colgante ovalado de la Virgen de Guadalupe con circonias cúbicas, en oro de 14K dos tonos"),
 ("YC1380","Señor Rey","Our Lady of Guadalupe Pendant with CZ — 14K yellow gold","Colgante Virgen de Guadalupe con CZ — oro amarillo 14K",53.00,149.72,"Small oval Our Lady of Guadalupe pendant with cubic zirconia, in 14K yellow gold","Colgante ovalado pequeño de la Virgen de Guadalupe con circonias cúbicas, en oro amarillo de 14K"),
 ("XR165","Señor Rey","Hollow Cross Pendant — 14K yellow gold","Colgante de Cruz Hueca — oro amarillo 14K",63.93,187.75,"Hollow cross pendant in 14K yellow gold","Colgante de cruz hueca en oro amarillo de 14K"),
 ("10C89","Señor Rey","Saint Christopher Medal — 10K yellow gold","Medalla de San Cristóbal — oro amarillo 10K",43.95,131.85,"Small oval Saint Christopher medal, solid with satin polish, 15mm, in 10K yellow gold","Medalla ovalada pequeña de San Cristóbal, sólida con acabado satinado, 15mm, en oro amarillo de 10K"),
 ("K5079","Señor Rey","Saint Christopher Medal — 14K yellow gold","Medalla de San Cristóbal — oro amarillo 14K",198.35,595.05,"Round Saint Christopher medal, solid and polished, 26mm, in 14K yellow gold","Medalla redonda de San Cristóbal, sólida y pulida, 26mm, en oro amarillo de 14K"),
 ("K4987","Señor Rey","Cross Pendant 25mm — 14K yellow gold","Colgante de Cruz 25mm — oro amarillo 14K",156.58,469.74,"Cross pendant, 25mm, in 14K yellow gold","Colgante de cruz, 25mm, en oro amarillo de 14K"),
 # Rings
 ("NR11","Señor Rey","Nugget Ring — Size 6, 14K yellow gold","Anillo Nugget — Talla 6, oro amarillo 14K",228.76,686.28,"Nugget ring, size 6, in 14K yellow gold","Anillo nugget, talla 6, en oro amarillo de 14K"),
 ("K5725","Señor Rey","Crucifix Ring — Size 7, 14K yellow gold","Anillo de Crucifijo — Talla 7, oro amarillo 14K",116.92,350.76,"Polished crucifix ring, size 7, in 14K yellow gold","Anillo de crucifijo pulido, talla 7, en oro amarillo de 14K"),
 ("R217","Señor Rey","Oval Signet Ring — Size 6, 14K yellow gold","Anillo Sello Ovalado — Talla 6, oro amarillo 14K",162.06,486.18,"Fancy oval signet ring, closed back, size 6, in 14K yellow gold","Anillo sello ovalado, parte trasera cerrada, talla 6, en oro amarillo de 14K"),
 ("D3102","Señor Rey","Free Form Ring — Size 6, 14K yellow gold","Anillo Forma Libre — Talla 6, oro amarillo 14K",114.23,342.69,"Free form ring, size 6, in 14K yellow gold","Anillo de forma libre, talla 6, en oro amarillo de 14K"),
 ("RS194","Señor Rey","Oval Signet Ring — Size 3, 14K yellow gold","Anillo Sello Ovalado — Talla 3, oro amarillo 14K",239.62,718.86,"Oval signet ring, open back, size 3, in 14K yellow gold. Note: size 3 is a very small size","Anillo sello ovalado, parte trasera abierta, talla 3, en oro amarillo de 14K. Nota: la talla 3 es una talla muy pequeña"),
]

def img_ok(url):
    out = subprocess.run(["curl","-s","-o","/dev/null","-w","%{url_effective}","-L","-I",url],
                         capture_output=True, text=True).stdout
    return "missingimage" not in out

def photo_base(sku):
    parts = sku.split("-")
    cands = [sku] + ["-".join(parts[:i]) for i in range(len(parts)-1, 0, -1)]
    for c in cands:
        if img_ok(f"https://images.jewelers.services/qgrepo/{c}.JPG?w=566&h=566"):
            return c
    return None

def gallery(base):
    urls = [f"https://images.jewelers.services/qgrepo/{base}.JPG?w=566&h=566"]
    for suf in ["--2","--3","--4","--5","--6","--7","--G01","--M00","--8"]:
        u = f"https://images.jewelers.services/qgrepo/{base}{suf}.JPG?w=566&h=566"
        if img_ok(u):
            urls.append(u)
    return urls

products, catalog, excluded = [], {}, []
for sku, brand, nEN, nES, cost, msrp, sEN, sES in P:
    base = photo_base(sku)
    if not base:
        excluded.append(sku); continue
    photos = gallery(base)
    price = int(round(cost*2)); was = int(round(msrp))
    pid = "qg-" + sku.lower()
    descEN = sEN + ".\\n\\nBrand new. This piece is ordered especially for you when you check out: delivery in 7 to 12 business days."
    descES = sES + ".\\n\\nNuevo. Esta pieza se ordena especialmente para ti al comprar: entrega en 7 a 12 días laborables."
    block = (
f'  {{ id:"{pid}", brand:"{brand}", cat:"Joyería",\n'
f'    name:"{nEN}", nameEs:"{nES}",\n'
f'    price:{price}, was:{was}, badge:"BajoPedido", rating:"",\n'
f'    desc:"{descEN}",\n'
f'    descEs:"{descES}",\n'
f'    meta:"Condition: New · Delivery: 7 to 12 business days",\n'
f'    metaEs:"Condición: Nuevo · Entrega: 7 a 12 días laborables",\n'
f'    photos:{json.dumps(photos)},\n'
f'    link:"", status:"live" }}')
    products.append(block)
    catalog[pid] = {"name": nEN, "amount": price*100}
    print(f"{pid}: photos={len(photos)} price={price}")

html = open("index.html").read()
marker = 'status:"live" },'
idx = html.rfind(marker)
assert idx > 0
insert_at = idx + len(marker)
new_html = html[:insert_at] + ",\n" + ",\n".join(products) + html[insert_at:]
open("index.html","w").write(new_html)
json.dump(catalog, open("/tmp/qg_catalog2.json","w"), ensure_ascii=False, indent=1)
print(f"INSERTED {len(products)} products; excluded(no photo): {excluded}")
