#!/usr/bin/env python3
"""Build Señor Rey Marketplace product entries from verified Quality Gold data (2026-11-26).
Price = 2x QG cost (keystone), rounded. was = QG MSRP when known.
Photo: first candidate SKU whose image is NOT the missingimage placeholder.
"""
import json, subprocess, sys

# sku, brand, nameEN, nameES, cost, msrp (None if unknown), specEN, specES
P = [
 # Cuban
 ("10BC154-18","Señor Rey","Cuban Link Chain 6mm — 18 in, 10K yellow gold","Cadena Cuban Link 6mm — 18 in, oro amarillo 10K",1150.38,3351.24,"Semi-solid Cuban link chain, 6mm wide, 18 inches, in 10K yellow gold","Cadena Cuban link semi-sólida, 6mm de ancho, 18 pulgadas, en oro amarillo de 10K"),
 ("BC154-7","Señor Rey","Miami Cuban Bracelet 6mm — 7 in, 14K yellow gold","Pulsera Miami Cuban 6mm — 7 in, oro amarillo 14K",747.14,2173.98,"Semi-solid Miami Cuban link bracelet, 6mm wide, 7 inches, in 14K yellow gold","Pulsera Miami Cuban semi-sólida, 6mm de ancho, 7 pulgadas, en oro amarillo de 14K"),
 ("DCID138-6","Señor Rey","ID Cuban Link Bracelet 4.5mm — 6 in, 14K yellow gold","Pulsera ID Cuban Link 4.5mm — 6 in, oro amarillo 14K",206.69,620.07,"Cuban link ID bracelet, 4.5mm wide, 6 inches, in 14K yellow gold. Sold without engraving","Pulsera ID de eslabón cubano, 4.5mm de ancho, 6 pulgadas, en oro amarillo de 14K. Se vende sin grabado"),
 ("10BC156-8","Señor Rey","Miami Cuban Bracelet 7.3mm — 8 in, 10K yellow gold","Pulsera Miami Cuban 7.3mm — 8 in, oro amarillo 10K",813.83,2371.21,"Semi-solid Miami Cuban link bracelet, 7.3mm wide, 8 inches, in 10K yellow gold","Pulsera Miami Cuban semi-sólida, 7.3mm de ancho, 8 pulgadas, en oro amarillo de 10K"),
 ("10BC201-8","Señor Rey","Miami Cuban Bracelet 5.25mm — 8 in, 10K yellow gold","Pulsera Miami Cuban 5.25mm — 8 in, oro amarillo 10K",443.17,1291.15,"Semi-solid Miami Cuban link bracelet, 5.25mm wide, 8 inches, in 10K yellow gold","Pulsera Miami Cuban semi-sólida, 5.25mm de ancho, 8 pulgadas, en oro amarillo de 10K"),
 ("10BC154-8","Señor Rey","Miami Cuban Bracelet 6mm — 8 in, 10K yellow gold","Pulsera Miami Cuban 6mm — 8 in, oro amarillo 10K",558.56,1627.18,"Semi-solid Miami Cuban link bracelet, 6mm wide, 8 inches, in 10K yellow gold","Pulsera Miami Cuban semi-sólida, 6mm de ancho, 8 pulgadas, en oro amarillo de 10K"),
 ("10BC154-20","Señor Rey","Cuban Link Chain 6mm — 20 in, 10K yellow gold","Cadena Cuban Link 6mm — 20 in, oro amarillo 10K",1273.58,3710.14,"Semi-solid Cuban link chain, 6mm wide, 20 inches, in 10K yellow gold","Cadena Cuban link semi-sólida, 6mm de ancho, 20 pulgadas, en oro amarillo de 10K"),
 ("BC155-22","Señor Rey","Miami Cuban Chain 6.75mm — 22 in, 14K yellow gold","Cadena Miami Cuban 6.75mm — 22 in, oro amarillo 14K",2543.69,7402.23,"Semi-solid Miami Cuban link chain, 6.75mm wide, 22 inches, in 14K yellow gold","Cadena Miami Cuban semi-sólida, 6.75mm de ancho, 22 pulgadas, en oro amarillo de 14K"),
 # Rope
 ("7151-18","Leslie's","Rope Chain 0.8mm — 18 in, 14K yellow gold","Cadena Rope 0.8mm — 18 in, oro amarillo 14K",94.08,275.40,"Rope chain, 0.8mm wide, 18 inches, in 14K yellow gold","Cadena rope, 0.8mm de ancho, 18 pulgadas, en oro amarillo de 14K"),
 ("016HL-18","Señor Rey","Rope Chain 2mm — 18 in, 14K yellow gold","Cadena Rope 2mm — 18 in, oro amarillo 14K",142.84,428.52,"Rope chain, 2mm wide, 18 inches, in 14K yellow gold","Cadena rope, 2mm de ancho, 18 pulgadas, en oro amarillo de 14K"),
 ("016HL-16","Señor Rey","Rope Chain 2mm — 16 in, 14K yellow gold","Cadena Rope 2mm — 16 in, oro amarillo 14K",124.72,None,"Rope chain, 2mm wide, 16 inches, in 14K yellow gold","Cadena rope, 2mm de ancho, 16 pulgadas, en oro amarillo de 14K"),
 ("10K023-7.5","Señor Rey","Diamond-Cut Rope Bracelet 3mm — 7.5 in, 10K yellow gold","Pulsera Rope Diamond-Cut 3mm — 7.5 in, oro amarillo 10K",374.30,1122.90,"Diamond-cut rope bracelet, 3mm wide, 7.5 inches, in 10K yellow gold","Pulsera rope con corte diamante, 3mm de ancho, 7.5 pulgadas, en oro amarillo de 10K"),
 ("10K023-18","Señor Rey","Diamond-Cut Rope Chain 3mm — 18 in, 10K yellow gold","Cadena Rope Diamond-Cut 3mm — 18 in, oro amarillo 10K",879.31,2633.64,"Diamond-cut rope chain, 3mm wide, 18 inches, in 10K yellow gold","Cadena rope con corte diamante, 3mm de ancho, 18 pulgadas, en oro amarillo de 10K"),
 ("10K023-20","Señor Rey","Diamond-Cut Rope Chain 3mm — 20 in, 10K yellow gold","Cadena Rope Diamond-Cut 3mm — 20 in, oro amarillo 10K",978.60,2935.80,"Diamond-cut rope chain, 3mm wide, 20 inches, in 10K yellow gold","Cadena rope con corte diamante, 3mm de ancho, 20 pulgadas, en oro amarillo de 10K"),
 ("023L-20","Señor Rey","Diamond-Cut Rope Chain 3mm — 20 in, 14K yellow gold","Cadena Rope Diamond-Cut 3mm — 20 in, oro amarillo 14K",1406.16,4218.48,"Diamond-cut rope chain, 3mm wide, 20 inches, in 14K yellow gold, with lobster clasp","Cadena rope con corte diamante, 3mm de ancho, 20 pulgadas, en oro amarillo de 14K, con cierre de langosta"),
 # Franco
 ("7175-18","Leslie's","Franco Chain 1.1mm — 18 in, 14K yellow gold","Cadena Franco 1.1mm — 18 in, oro amarillo 14K",389.45,1140.21,"Franco chain, 1.1mm wide, 18 inches, in 14K yellow gold","Cadena franco, 1.1mm de ancho, 18 pulgadas, en oro amarillo de 14K"),
 ("7175-20","Leslie's","Franco Chain 1.1mm — 20 in, 14K yellow gold","Cadena Franco 1.1mm — 20 in, oro amarillo 14K",424.84,1243.84,"Franco chain, 1.1mm wide, 20 inches, in 14K yellow gold","Cadena franco, 1.1mm de ancho, 20 pulgadas, en oro amarillo de 14K"),
 # Figaro
 ("10BC94-7","Señor Rey","Figaro Bracelet 4.4mm — 7 in, 10K yellow gold","Pulsera Fígaro 4.4mm — 7 in, oro amarillo 10K",167.11,487.01,"Semi-solid Figaro link bracelet, 4.4mm wide, 7 inches, in 10K yellow gold","Pulsera de eslabón fígaro semi-sólida, 4.4mm de ancho, 7 pulgadas, en oro amarillo de 10K"),
 ("10BC94-20","Señor Rey","Figaro Chain 4.4mm — 20 in, 10K yellow gold","Cadena Fígaro 4.4mm — 20 in, oro amarillo 10K",412.51,1202.19,"Semi-solid Figaro link chain, 4.4mm wide, 20 inches, in 10K yellow gold","Cadena de eslabón fígaro semi-sólida, 4.4mm de ancho, 20 pulgadas, en oro amarillo de 10K"),
 # Tennis
 ("BM9157-132-LG","Señor Rey","Tennis Bracelet 1 1/3 ct lab-grown diamonds — 7 in, 14K yellow gold","Pulsera Tennis 1 1/3 ct diamantes lab-grown — 7 in, oro amarillo 14K",408.93,1208.79,"Tennis bracelet with 1 1/3 ct total of lab-grown diamonds, 7 inches, in 14K yellow gold","Pulsera tennis con 1 1/3 ct en total de diamantes creados en laboratorio, 7 pulgadas, en oro amarillo de 14K"),
 ("BM9157-132-WLG","Señor Rey","Tennis Bracelet 1 1/3 ct lab-grown diamonds — 7 in, 14K white gold","Pulsera Tennis 1 1/3 ct diamantes lab-grown — 7 in, oro blanco 14K",408.93,1208.79,"Tennis bracelet with 1 1/3 ct total of lab-grown diamonds, 7 inches, in 14K white gold","Pulsera tennis con 1 1/3 ct en total de diamantes creados en laboratorio, 7 pulgadas, en oro blanco de 14K"),
 ("QG6994-18","Señor Rey","CZ Tennis Necklace — 18 in, rhodium-plated sterling silver","Collar Tennis de CZ — 18 in, plata esterlina rodiada",126.34,464.35,"Tennis necklace with cubic zirconia, 18 inches, in rhodium-plated sterling silver","Collar tennis con circonias cúbicas, 18 pulgadas, en plata esterlina con baño de rodio"),
 ("QX355CZ","Señor Rey","CZ Tennis Bracelet 3mm — 7 in, sterling silver","Pulsera Tennis de CZ 3mm — 7 in, plata esterlina",76.65,280.35,"Tennis bracelet with cubic zirconia, 3mm wide, 7 inches, in sterling silver","Pulsera tennis con circonias cúbicas, 3mm de ancho, 7 pulgadas, en plata esterlina"),
 # Religious
 ("XR1862","Señor Rey","Solid Cross Pendant — 14K yellow gold","Colgante de Cruz Sólida — oro amarillo 14K",27.65,82.95,"Polished solid cross pendant in 14K yellow gold","Colgante de cruz sólida pulida en oro amarillo de 14K"),
 ("PM4958-010-WA","Señor Rey","Diamond Cross Pendant 1/10 ct — 14K white gold","Colgante de Cruz con Diamantes 1/10 ct — oro blanco 14K",127.01,371.85,"Cross pendant with 1/10 ct of diamonds, in 14K white gold","Colgante de cruz con 1/10 ct de diamantes, en oro blanco de 14K"),
 ("PM4958-010-YA","Señor Rey","Diamond Cross Pendant 1/10 ct — 14K yellow gold","Colgante de Cruz con Diamantes 1/10 ct — oro amarillo 14K",124.65,364.93,"Cross pendant with 1/10 ct of diamonds, in 14K yellow gold","Colgante de cruz con 1/10 ct de diamantes, en oro amarillo de 14K"),
 ("K4318","Señor Rey","Reversible Cross Pendant 36mm — 14K yellow gold","Colgante de Cruz Reversible 36mm — oro amarillo 14K",144.83,409.59,"Reversible cross pendant, textured on one side and polished on the back, 36 x 18mm, in 14K yellow gold","Colgante de cruz reversible, texturizado por un lado y pulido por el reverso, 36 x 18mm, en oro amarillo de 14K"),
 ("XR918","Señor Rey","Angel Pendant with Heart — 14K yellow gold","Colgante de Angelito con Corazón — oro amarillo 14K",55.81,167.43,"Angel pendant with heart in 14K yellow gold","Colgante de angelito con corazón en oro amarillo de 14K"),
 ("K6312","Señor Rey","Crucifix Pendant — 14K white gold","Colgante de Crucifijo — oro blanco 14K",51.09,153.27,"Crucifix pendant in 14K white gold","Colgante de crucifijo en oro blanco de 14K"),
 # Initials
 ("PM8365A-002-YA","Señor Rey","Initial Pendant 'A' with diamonds — 14K yellow gold","Colgante Inicial 'A' con diamantes — oro amarillo 14K",83.78,245.28,"Initial letter A pendant with diamonds, in 14K yellow gold","Colgante con la inicial A y diamantes, en oro amarillo de 14K"),
 ("PM8365A-002-WA","Señor Rey","Initial Pendant 'A' with diamonds — 14K white gold","Colgante Inicial 'A' con diamantes — oro blanco 14K",86.14,252.20,"Initial letter A pendant with diamonds, in 14K white gold","Colgante con la inicial A y diamantes, en oro blanco de 14K"),
 ("PM8365M-003-YA","Señor Rey","Initial Pendant 'M' with diamonds — 14K yellow gold","Colgante Inicial 'M' con diamantes — oro amarillo 14K",129.40,378.84,"Initial letter M pendant with diamonds, in 14K yellow gold","Colgante con la inicial M y diamantes, en oro amarillo de 14K"),
 ("PM8365J-003-YA","Señor Rey","Initial Pendant 'J' with diamonds — 14K yellow gold","Colgante Inicial 'J' con diamantes — oro amarillo 14K",81.34,238.14,"Initial letter J pendant with diamonds, in 14K yellow gold","Colgante con la inicial J y diamantes, en oro amarillo de 14K"),
 ("PM8365C-002-YA","Señor Rey","Initial Pendant 'C' with diamonds — 14K yellow gold","Colgante Inicial 'C' con diamantes — oro amarillo 14K",81.73,239.29,"Initial letter C pendant with diamonds, in 14K yellow gold","Colgante con la inicial C y diamantes, en oro amarillo de 14K"),
 ("PM8365D-003-YA","Señor Rey","Initial Pendant 'D' with diamonds — 14K yellow gold","Colgante Inicial 'D' con diamantes — oro amarillo 14K",100.97,295.61,"Initial letter D pendant with diamonds, in 14K yellow gold","Colgante con la inicial D y diamantes, en oro amarillo de 14K"),
 # Studs
 ("EM1006-025-LD","Señor Rey","Diamond Stud Earrings 1/4 ct lab-grown — 14K gold","Aretes Stud de Diamantes 1/4 ct lab-grown — oro 14K",146.30,426.30,"Pair of solitaire stud earrings with 1/4 ct total of lab-grown diamonds, in 14K gold","Par de aretes stud solitarios con 1/4 ct en total de diamantes creados en laboratorio, en oro de 14K"),
 ("EM1006-050-LG","Señor Rey","Diamond Stud Earrings 1/2 ct lab-grown — 14K yellow gold","Aretes Stud de Diamantes 1/2 ct lab-grown — oro amarillo 14K",203.78,593.78,"Pair of solitaire stud earrings with 1/2 ct total of lab-grown diamonds, in 14K yellow gold","Par de aretes stud solitarios con 1/2 ct en total de diamantes creados en laboratorio, en oro amarillo de 14K"),
 ("EM1006-050-WLG","Señor Rey","Diamond Stud Earrings 1/2 ct lab-grown — 14K white gold","Aretes Stud de Diamantes 1/2 ct lab-grown — oro blanco 14K",203.78,593.78,"Pair of solitaire stud earrings with 1/2 ct total of lab-grown diamonds, in 14K white gold","Par de aretes stud solitarios con 1/2 ct en total de diamantes creados en laboratorio, en oro blanco de 14K"),
 ("EM1006-075-LG","Señor Rey","Diamond Stud Earrings 3/4 ct lab-grown — 14K yellow gold","Aretes Stud de Diamantes 3/4 ct lab-grown — oro amarillo 14K",256.03,746.03,"Pair of solitaire stud earrings with 3/4 ct total of lab-grown diamonds, in 14K yellow gold","Par de aretes stud solitarios con 3/4 ct en total de diamantes creados en laboratorio, en oro amarillo de 14K"),
 ("EM1006-100-LG","Señor Rey","Diamond Stud Earrings 1 ct lab-grown — 14K yellow gold","Aretes Stud de Diamantes 1 ct lab-grown — oro amarillo 14K",323.95,943.95,"Pair of solitaire stud earrings with 1 ct total of lab-grown diamonds, in 14K yellow gold","Par de aretes stud solitarios con 1 ct en total de diamantes creados en laboratorio, en oro amarillo de 14K"),
 # Hoops
 ("10ER250","Señor Rey","Textured Oval Hoop Earrings — 10K yellow gold","Argollas Ovaladas Texturizadas — oro amarillo 10K",44.84,127.78,"Pair of textured oval hoop earrings in 10K yellow gold","Par de argollas ovaladas texturizadas en oro amarillo de 10K"),
 ("GK254","Señor Rey","Heart Hoop Earrings 9mm — 14K yellow gold","Argollas de Corazón 9mm — oro amarillo 14K",54.61,163.83,"Pair of heart hoop earrings, 9mm, in 14K yellow gold","Par de argollas en forma de corazón, 9mm, en oro amarillo de 14K"),
 ("T935","Señor Rey","Classic Hoop Earrings 3 x 35mm — 14K yellow gold","Argollas Clásicas 3 x 35mm — oro amarillo 14K",333.99,943.03,"Pair of polished classic round tube hoop earrings, 3 x 35mm, in 14K yellow gold","Par de argollas clásicas redondas pulidas, 3 x 35mm, en oro amarillo de 14K"),
 ("T943","Señor Rey","Classic Hoop Earrings 3 x 50mm — 14K yellow gold","Argollas Clásicas 3 x 50mm — oro amarillo 14K",485.41,1370.75,"Pair of polished classic round tube hoop earrings, 3 x 50mm, in 14K yellow gold","Par de argollas clásicas redondas pulidas, 3 x 50mm, en oro amarillo de 14K"),
 ("T947","Señor Rey","Classic Hoop Earrings 4 x 40mm — 14K yellow gold","Argollas Clásicas 4 x 40mm — oro amarillo 14K",448.10,1265.34,"Pair of polished classic round tube hoop earrings, 4 x 40mm, in 14K yellow gold","Par de argollas clásicas redondas pulidas, 4 x 40mm, en oro amarillo de 14K"),
 ("XY1211","Señor Rey","Endless Tube Hoop Earrings 1.2 x 40mm — 14K yellow gold","Argollas Endless 1.2 x 40mm — oro amarillo 14K",151.78,432.70,"Pair of polished endless tube hoop earrings, 1.2 x 40mm, in 14K yellow gold","Par de argollas endless pulidas, 1.2 x 40mm, en oro amarillo de 14K"),
 ("T948L","Señor Rey","Lightweight Tube Hoop Earrings 4 x 35mm — 14K yellow gold","Argollas Ligeras 4 x 35mm — oro amarillo 14K",327.22,924.16,"Pair of polished lightweight tube hoop earrings, 4 x 35mm, in 14K yellow gold","Par de argollas ligeras pulidas, 4 x 35mm, en oro amarillo de 14K"),
 ("LE1283","Leslie's","Lightweight Hoop Earrings — 14K yellow gold","Argollas Ligeras — oro amarillo 14K",369.26,1053.48,"Pair of polished lightweight hoop earrings in 14K yellow gold","Par de argollas ligeras pulidas en oro amarillo de 14K"),
 # Clover
 ("K5267","Señor Rey","Four-Leaf Clover Pendant — 14K yellow gold","Colgante de Trébol de 4 Hojas — oro amarillo 14K",84.27,252.81,"Four-leaf clover pendant in 14K yellow gold","Colgante de trébol de cuatro hojas en oro amarillo de 14K"),
 ("SF3323-7","Señor Rey","Quatrefoil Bead Bracelet — 7 in, 14K yellow gold","Pulsera Quatrefoil con Cuentas — 7 in, oro amarillo 14K",222.71,629.95,"Quatrefoil bracelet with beads, 7 inches plus extender, in 14K yellow gold","Pulsera quatrefoil con cuentas, 7 pulgadas más extensión, en oro amarillo de 14K"),
 ("XP5054","Señor Rey","Quatrefoil Necklace — 18 in, 14K yellow gold","Collar Quatrefoil — 18 in, oro amarillo 14K",203.06,609.18,"Quatrefoil necklace, 18 inches, in 14K yellow gold","Collar quatrefoil, 18 pulgadas, en oro amarillo de 14K"),
 ("LE3081","Leslie's","Clover Post Earrings — 14K yellow gold","Aretes de Trébol — oro amarillo 14K",206.63,605.01,"Pair of polished and diamond-cut clover post earrings in 14K yellow gold","Par de aretes de trébol pulidos con corte diamante en oro amarillo de 14K"),
 ("LF2371-18","Leslie's","Clover Station Necklace — 18 in, 14K yellow gold","Collar de Tréboles — 18 in, oro amarillo 14K",374.99,1097.93,"Clover station necklace, 18 inches, in 14K yellow gold, polished and diamond-cut","Collar con estaciones de trébol, 18 pulgadas, en oro amarillo de 14K, pulido con corte diamante"),
 ("LF2371-7.5","Leslie's","Clover Station Bracelet — 7.5 in, 14K yellow gold","Pulsera de Tréboles — 7.5 in, oro amarillo 14K",525.86,1539.70,"Clover station bracelet, 7.5 inches, in 14K yellow gold, polished and diamond-cut","Pulsera con estaciones de trébol, 7.5 pulgadas, en oro amarillo de 14K, pulida con corte diamante"),
 ("14HRN513Y18","Herco","Gemstone Quatrefoil Station Necklace — 18 in, 14K yellow gold","Collar Quatrefoil con Gemas — 18 in, oro amarillo 14K",494.56,1441.36,"Quatrefoil station necklace with gemstones, 18 inches, in 14K yellow gold","Collar con estaciones quatrefoil y gemas, 18 pulgadas, en oro amarillo de 14K"),
 ("10ER403","Señor Rey","Mother-of-Pearl Clover Earrings — 10K yellow gold","Aretes de Trébol de Nácar — oro amarillo 10K",61.75,174.69,"Pair of mother-of-pearl clover post earrings in 10K yellow gold","Par de aretes de trébol de nácar en oro amarillo de 10K"),
 ("10C4987","Señor Rey","Mother-of-Pearl Clover Pendant — 10K yellow gold","Colgante de Trébol de Nácar — oro amarillo 10K",40.69,115.17,"Mother-of-pearl clover pendant in 10K yellow gold","Colgante de trébol de nácar en oro amarillo de 10K"),
 # Favorites misc
 ("SF417-7.5","Señor Rey","Fancy Rolo Link Bracelet 5mm — 7.5 in, 14K yellow gold","Pulsera Rolo Fancy 5mm — 7.5 in, oro amarillo 14K",634.95,1797.97,"Polished fancy rolo link bracelet, 5mm wide, 7.5 inches, in 14K yellow gold","Pulsera de eslabón rolo fancy pulida, 5mm de ancho, 7.5 pulgadas, en oro amarillo de 14K"),
 ("SF3336-7.75","Señor Rey","Paperclip and Rolo Link Bracelet — 7.75 in, 14K yellow gold","Pulsera Paperclip y Rolo — 7.75 in, oro amarillo 14K",234.28,683.20,"Polished paperclip and rolo link bracelet, 7.75 inches, in 14K yellow gold","Pulsera de eslabones paperclip y rolo pulidos, 7.75 pulgadas, en oro amarillo de 14K"),
 ("LF1529-7.5","Leslie's","Fancy Link Bracelet 4.5mm — 7.5 in, 14K yellow gold","Pulsera Fancy Link 4.5mm — 7.5 in, oro amarillo 14K",551.04,1613.36,"Polished fancy link bracelet, 4.5mm wide, 7.5 inches with 1 inch extender, in 14K yellow gold","Pulsera de eslabón fancy pulida, 4.5mm de ancho, 7.5 pulgadas con 1 pulgada de extensión, en oro amarillo de 14K"),
 ("14HRB592Y","Herco","Tapered Flexible Cuff Bangle — 14K yellow gold","Bangle Cuff Flexible — oro amarillo 14K",617.10,1799.58,"Polished tapered flexible cuff bangle in 14K yellow gold","Bangle tipo cuff flexible y pulido en oro amarillo de 14K"),
 ("14HRB589Y","Herco","Double Loop Knot Cuff Bangle — 14K yellow gold","Bangle Cuff de Doble Nudo — oro amarillo 14K",946.46,2760.04,"Polished double loop knot flexible cuff bangle in 14K yellow gold","Bangle tipo cuff flexible con doble nudo, pulido, en oro amarillo de 14K"),
 ("QRS3566","Reflections","Heart Bead Blue/Green Enamel — sterling silver","Cuenta Corazón Azul/Verde Esmaltada — plata esterlina",21.77,49.46,"Reflections heart bead with blue and green enamel, in sterling silver. Compatible with charm bracelets","Cuenta de corazón Reflections con esmalte azul y verde, en plata esterlina. Compatible con pulseras de charms"),
 ("QRS3567","Reflections","Heart Bead Blue/Purple Enamel — sterling silver","Cuenta Corazón Azul/Morada Esmaltada — plata esterlina",21.77,49.46,"Reflections heart bead with blue and purple enamel, in sterling silver. Compatible with charm bracelets","Cuenta de corazón Reflections con esmalte azul y morado, en plata esterlina. Compatible con pulseras de charms"),
 ("QR7181","Señor Rey","CZ Stars Adjustable Ring — sterling silver","Anillo Ajustable de Estrellas con CZ — plata esterlina",11.09,41.03,"Adjustable bypass ring with CZ stars, rhodium-plated sterling silver","Anillo ajustable con estrellas de circonia cúbica, plata esterlina rodiada"),
 ("QR6321","Señor Rey","Half Moon and Sun Adjustable Ring — sterling silver","Anillo Ajustable Luna y Sol — plata esterlina",6.97,26.98,"Adjustable half moon and sun ring with orange CZ, in sterling silver","Anillo ajustable de media luna y sol con circonia naranja, en plata esterlina"),
 ("QR6205","Señor Rey","CZ Arrow Adjustable Ring — sterling silver","Anillo Ajustable Flecha con CZ — plata esterlina",17.56,64.12,"Adjustable arrow ring with cubic zirconia, rhodium-plated sterling silver","Anillo ajustable de flecha con circonia cúbica, plata esterlina rodiada"),
 ("SRE1857","Chisel","C-Hoop Earrings Yellow IP — stainless steel","Argollas C con Baño Amarillo — acero inoxidable",8.62,24.62,"Textured C-hoop earrings with yellow IP plating, in stainless steel","Argollas en C texturizadas con baño IP amarillo, en acero inoxidable"),
 ("SRE1819","Chisel","Hinged Hoop Earrings Rose IP with CZ 3mm — stainless steel","Argollas con Bisagra Baño Rosa y CZ 3mm — acero inoxidable",15.94,44.90,"Hinged hoop earrings, 3mm, with rose IP plating and multicolor CZ, in stainless steel","Argollas con bisagra de 3mm, baño IP rosa y circonias multicolor, en acero inoxidable"),
]

def photo_for(sku):
    cands = [sku]
    parts = sku.split("-")
    for i in range(len(parts) - 1, 0, -1):
        cands.append("-".join(parts[:i]))
    for c in cands:
        url = f"https://images.jewelers.services/qgrepo/{c}.JPG?w=566&h=566"
        out = subprocess.run(["curl", "-s", "-o", "/dev/null", "-w", "%{url_effective}",
                              "-L", "-I", url], capture_output=True, text=True).stdout
        if "missingimage" not in out:
            return url, c
    return None, None

results, catalog, excluded = [], {}, []
for sku, brand, nEN, nES, cost, msrp, sEN, sES in P:
    url, used = photo_for(sku)
    if not url:
        excluded.append(sku); continue
    price = int(round(cost * 2))
    was = int(round(msrp)) if msrp else price
    pid = "qg-" + sku.lower()
    descEN = sEN + ".\n\nBrand new. This piece is ordered especially for you when you check out: delivery in 7 to 12 business days."
    descES = sES + ".\n\nNuevo. Esta pieza se ordena especialmente para ti al comprar: entrega en 7 a 12 días laborables."
    results.append({
        "id": pid, "brand": brand, "cat": "Joyería",
        "name": nEN, "nameEs": nES, "price": price, "was": was,
        "badge": "", "rating": "", "desc": descEN, "descEs": descES,
        "meta": "Condition: New · Delivery: 7 to 12 business days",
        "metaEs": "Condición: Nuevo · Entrega: 7 a 12 días laborables",
        "photos": [url], "link": "", "status": "live", "_sku": sku, "_photoSku": used,
    })
    catalog[pid] = {"name": nEN, "amount": price * 100}

json.dump({"products": results, "catalog": catalog, "excluded_no_photo": excluded},
          open("/tmp/qg_products.json", "w"), ensure_ascii=False, indent=1)
print(f"OK products={len(results)} excluded={excluded}")
