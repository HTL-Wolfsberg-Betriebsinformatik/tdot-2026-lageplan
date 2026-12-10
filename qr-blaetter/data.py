# Gemeinsame Daten für Karte (index.html) und QR-Blätter – Lageplan V2 (09.12.2026)
URL = "https://htl-wolfsberg-betriebsinformatik.github.io/tdot-2026-lageplan/"
COG = "M12.00 4.40L14.05 1.70L16.02 2.30L16.22 5.68L17.37 6.63L20.73 6.17L21.70 7.98L19.45 10.52L19.60 12.00L22.30 14.05L21.70 16.02L18.32 16.22L17.37 17.37L17.83 20.73L16.02 21.70L13.48 19.45L12.00 19.60L9.95 22.30L7.98 21.70L7.78 18.32L6.63 17.37L3.27 17.83L2.30 16.02L4.55 13.48L4.40 12.00L1.70 9.95L2.30 7.98L5.68 7.78L6.63 6.63L6.17 3.27L7.98 2.30L10.52 4.55zM12 8.6a3.4 3.4 0 1 0 0 6.8 3.4 3.4 0 0 0 0-6.8z"
# key: (Nr, Name, Farbe, Iconfarbe, Icon-Pfad)
AREA = {
 'a1': (1, 'Ankommen & Schulleben', '#eef0ff', '#1b2340', 'M12 3 2.5 11h2.5v10h5v-6h4v6h5V11h2.5z'),
 'a2': (2, 'Fertigung & Maschinen', '#9fb2c8', '#0b1622', 'M20.5 6.8a5 5 0 0 1-6.3 6.2L6.6 20.6a1.9 1.9 0 0 1-2.7 0l-.5-.5a1.9 1.9 0 0 1 0-2.7L11 9.8a5 5 0 0 1 6.2-6.3l-3.1 3.1.6 2.7 2.7.6z'),
 'a3': (3, 'Werkstoffe & Formgebung', '#d9783f', '#ffffff', 'M12.5 2c.8 4 5.5 6.2 5.5 11.5a6 6 0 0 1-12 0c0-3.4 2.2-4.8 2.6-7.7 1.6 1.2 2.6 3 2.6 5 1.7-2 2.1-5.6 1.3-8.8z'),
 'a4': (4, 'E-Mobilität', '#22d3ee', '#062a33', 'M13.5 2 4 14h6.5l-1.5 8L19 10h-6.5z'),
 'a5': (5, 'Nachhaltigkeit', '#a3e635', '#142607', 'M20.5 3.5C10 3.5 3.5 8.5 3.5 15c0 1.9.6 3.6 1.6 5l1.5-1.5C9 13.5 12.8 10.6 17 9.2c-4.3 2.4-7.7 6-9.4 10.6A8 8 0 0 0 11 20.5c6.5 0 9.5-6.5 9.5-17z'),
 'a6': (6, 'Automatisierung', '#e26bf0', '#ffffff', COG),
 'a7': (7, 'Robotik & KI', '#8b5cf6', '#ffffff', 'M11 1.5h2v3.5h4a3 3 0 0 1 3 3V16a3 3 0 0 1-3 3H7a3 3 0 0 1-3-3V8a3 3 0 0 1 3-3h4zM8.7 9.6a1.7 1.7 0 1 0 0 3.4 1.7 1.7 0 0 0 0-3.4zm6.6 0a1.7 1.7 0 1 0 0 3.4 1.7 1.7 0 0 0 0-3.4zM9 14.6v1.6h6v-1.6zM1.5 10h1.6v4H1.5zm19.4 0h1.6v4h-1.6z'),
 'a8': (8, 'Elektronik', '#f7a8c4', '#3a0d1f', 'M6.5 6.5h11v11h-11zM9 2.5h2v3H9zm4 0h2v3h-2zM9 18.5h2v3H9zm4 0h2v3h-2zM2.5 9h3v2h-3zm0 4h3v2h-3zm16-4h3v2h-3zm0 4h3v2h-3zM10 10v4h4v-4z'),
 'a9': (9, 'Digital & Wirtschaft', '#16b8a0', '#ffffff', 'M7 6.5h10a5 5 0 0 1 5 5V14a3 3 0 0 1-5.5 1.7L15 13.5H9l-1.5 2.2A3 3 0 0 1 2 14v-2.5a5 5 0 0 1 5-5zM6.2 9.4V11H4.6v1.6h1.6v1.6h1.6v-1.6h1.6V11H7.8V9.4zm9.8.2a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4zm2.2 2a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z'),
}
DEP = {'AT': ('Automatisierungstechnik', '#ff5a5a'), 'BI': ('Betriebsinformatik', '#4da3ff'), 'ME': ('Mechatronik', '#ffc93c'), 'WIM': ('Wirtschaftsingenieurwesen – Maschinenbau', '#3ddc84')}
# (Nr, Name, Raum, Bereich, Position, Fachrichtungen, Beschreibung, Rätselfrage oder None)
S = [
 (1,'Empfang','Aula','a1',(118,627),['ALLE'],'In der Aula vor dem Konferenzzimmer – Start & Ziel. Hier gibt’s für dein Lösungswort einen Stempel und ein Goodie!','Wofür steht HTL?'),
 (2,'CNC','E126','a2',(1016,777),['AT','ME','WIM'],'Computergesteuertes Fräsen & Drehen','Wofür steht CNC?'),
 (3,'Tischlerei','E152','a3',(1165,777),['AT'],'Holzbearbeitung mit Maschinen',None),
 (4,'Spritzguss','E154','a3',(1388,731),['AT','ME','WIM'],'Kunststoffteile aus der Form',None),
 (5,'E-Racing Team','E158','a4',(1371,537),['ME'],'E-Racing & innovative E-Mobility','Was treibt ein Elektro-Kart an?'),
 (6,'Kreislaufwirtschaft','E160','a5',(1371,421),['WIM'],'Plastikpreneur & Recycling','Was passiert beim Kunststoff-Recycling?'),
 (7,'Schmiede','E161','a3',(1478,376),['AT','ME','WIM'],'Feuer & Grundlagen der Umformtechnik','Welche Glühfarbe hat sehr heißer Stahl?'),
 (8,'Maschinenhalle','E155','a2',(1163,463),['AT','BI','ME','WIM'],'Grundlagen der Fertigung – vom Rohteil zum fertigen Produkt',None),
 (9,'Digitalisierung','E143','a9',(1143,195),['BI'],'AR – VR – KI – Gaming',None),
 (10,'Nice Room','E099','a9',(690,210),['WIM'],'Wirtschaft: moderne Produktentwicklung','Wie nennt man das erste Testmodell eines neuen Produkts?'),
 (11,'Factory Labs','E101','a7',(712,300),['AT','BI'],'Roboter, fahrerloses Transportsystem (FTS), SPS, digitaler Zwilling','Wofür steht FTS?'),
 (12,'Sustainability & Renewable Energy Lab','E102','a5',(557,355),['WIM'],'Energie der Zukunft',None),
 (13,'Innospace & AUT-Labor','E105','a6',(743,377),['AT','ME'],'3D-Druck & Automatisierung',None),
 (14,'Mechatronik','E106','a8',(557,436),['ME'],'Platinen, Elektronik, Programmieren',None),
 (15,'Robotik & KI-Labor','E109','a7',(713,461),['BI'],'Humanoide Roboter, KI',None),
 (16,'MSRT','E111','a6',(713,553),['AT'],'Mess-, Steuer- und Regeltechnik: SPS – Pneumatik – Automatisierung','Womit arbeitet die Pneumatik?'),
 (17,'Embedded Systems','E110','a8',(549,543),['BI'],'Mikrocontroller & eingebettete Elektronik','Was ist ein Mikrocontroller?'),
 (18,'Projekte & Schulsport','Gang West','a1',(400,306),['ALLE'],'Erasmus+, Gesunde Schule, Junior Company & mehr',None),
]
NS = len(S)
BLK=[[65,278,545,52],[65,278,60,378],[65,598,570,58],[316,568,153,30],[510,328,95,270],[603,240,830,446],[603,180,42,60],[645,180,92,62],[957,148,570,92],[1430,330,95,90],[1430,420,135,110],[1430,530,135,155],[957,686,570,182]]
RM=[[645,180,92,62,10],[645,272,153,55,11],[645,327,153,90,13],[645,417,153,90,15],[645,507,153,90,16],[510,328,95,60,12],[510,388,95,102,14],[510,490,95,108,17],[287,278,223,52,18],[85,598,202,58,1],[1075,148,135,92,9],[1075,272,180,382,8],[1340,368,62,105,6],[1340,475,62,122,5],[1432,330,93,90,7],[957,686,118,182,2],[1075,686,183,182,3],[1346,686,86,120,4],[957,272,118,385],[1255,272,85,385],[1258,686,88,182],[1432,686,93,182],[957,148,118,92],[1210,148,317,92],[1430,420,135,110],[1430,530,135,155]]
N={'A':(633,627),'B':(633,668),'C2':(1017,668),'C3':(1165,668),'C4':(1390,668),'D':(1418,668),'E5':(1418,537),'E6':(1418,421),'E7':(1418,376),'F':(1418,255),'G8':(1165,255),'G9':(1143,255),'H':(712,255),'H10':(690,255),'I':(633,255),'K':(633,306),'J12':(633,355),'J13':(633,377),'J14':(633,436),'J15':(633,461),'J17':(633,543),'J16':(633,553),'L':(97,306),'M':(97,627)}
for s in S: N['s%d'%s[0]]=s[4]
ROAD=[('s1','A'),('A','B'),('B','C2'),('C2','C3'),('C3','C4'),('C4','D'),('D','E5'),('E5','E6'),('E6','E7'),('E7','F'),('F','G8'),('G8','G9'),('G9','H'),('H','H10'),('H10','I'),('I','K'),('K','J12'),('J12','J13'),('J13','J14'),('J14','J15'),('J15','J17'),('J17','J16'),('J16','A'),('K','s18'),('s18','L'),('L','M'),('M','s1')]
SPUR=[('s2','C2'),('s3','C3'),('s4','C4'),('s5','E5'),('s6','E6'),('s7','E7'),('s8','G8'),('s9','G9'),('s10','H10'),('s11','H'),('s12','J12'),('s13','J13'),('s14','J14'),('s15','J15'),('s16','J16'),('s17','J17')]

def js():
    import json
    area = {k: {'n': v[0], 'name': v[1], 'col': v[2], 'ink': v[3], 'd': v[4]} for k, v in AREA.items()}
    dep = {k: {'n': v[0], 'c': v[1]} for k, v in DEP.items()}
    st = [{'n': s[0], 'name': s[1], 'room': s[2], 'cat': s[3], 'p': list(s[4]), 'dep': s[5], 'd': s[6], 'q': s[7]} for s in S]
    nodes = {k: list(v) for k, v in N.items() if not k.startswith('s')}
    J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
    return ('/*DATA*/const AREA=' + J(area) + ';\nconst DEP=' + J(dep) + ';\nconst S=' + J(st) + ';\nconst NS=S.length;\nconst BLK=' + J(BLK) + ';\nconst RM=' + J(RM) +
            ';\nconst N=' + J(nodes) + ';\nS.forEach(s=>N[\'s\'+s.n]=s.p);\nconst ROAD=' + J([list(r) for r in ROAD]) + ';\nconst SPUR=' + J([list(r) for r in SPUR]) + ';/*END*/')
