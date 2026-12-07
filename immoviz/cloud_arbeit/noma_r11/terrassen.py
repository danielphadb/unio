f='/home/user/unio-immoviz/immoviz/projects/noma-shg13/project.yaml'
t=open(f).read().split('\n')
s=next(i for i,l in enumerate(t) if l.startswith("    # Runde 11 (Nutzer 24.11.2026): Dachterrassen"))
e=max(i for i,l in enumerate(t) if 'gruppe: ausstattung_top25' in l or 'gruppe: ausstattung_top24' in l or 'gruppe: ausstattung_top23' in l or 'gruppe: ausstattung_top26' in l)
Q="Ausstattung (Staging) Runde 11b, Nutzer 24.11.2026 (Terrassen gemuetlich, Whirlpool und Outdoor-Kueche)"
F=lambda v: f"{v:.3f}".rstrip('0').rstrip('.') if isinstance(v,float) else str(v)
L=lambda xs: "["+", ".join(F(float(x)) for x in xs)+"]"
def q(g,box,z,mat,note=""): return f"    - {{gruppe: {g}, typ: quader, box: {L(box)}, z: {L(z)}, mat: {mat}, quelle: \"{Q}{note}\"}}"
def zy(g,c,r,z,mat): return f"    - {{gruppe: {g}, typ: zylinder, c: {L(c)}, r: {F(r)}, z: {L(z)}, mat: {mat}, quelle: \"{Q}\"}}"
def m(g,mod,box,z,vorne,extra=""):
    zs = L(z) if isinstance(z,(list,tuple)) else F(z)
    return f"    - {{gruppe: {g}, typ: modell, modell: {mod}, box: {L(box)}, z: {zs}, vorne: {vorne}{extra}, quelle: \"{Q}; Modell {mod} (modelle_bibliothek.yaml)\"}}"
P='", farbe: "#C8C6C1"'
FB=', farbe: "#C8C6C1"'
def kuebel(g,c,z0,mod="olivenbaum",h=2.6):
    return [zy(g,c,0.32,[z0,round(z0+0.55,2)],"aus_kuebel"), zy(g,c,0.29,[round(z0+0.55,2),round(z0+0.565,3)],"nb_erde"),
            m(g,mod,[c[0]-0.55,c[1]-0.55,c[0]+0.55,c[1]+0.55],[round(z0+0.55,2),round(z0+h,2)],"a-",", skalierung: frei, klasse: vegetation")]
def lounge(g,x0,yb,z):
    """Sofa (Blick -y), Feuertisch, zwei Sessel (Blick +y), Teppich; x0 linke Kante, yb Ruecken des Sofas (oben)."""
    return [q(g,[x0-0.2,yb-3.9,x0+2.4,yb-0.6],[z,z+0.012],"aus_teppich"," (Outdoor-Teppich)"),
            m(g,"lounge_sofa",[x0,yb-1.09,x0+2.2,yb],z,"b-",FB),
            q(g,[x0+0.55,yb-2.15,x0+1.65,yb-1.45],[z,z+0.38],"aus_stein_dunkel"," (Feuertisch Stein)"),
            q(g,[x0+0.75,yb-1.95,x0+1.45,yb-1.65],[z+0.38,z+0.40],"aus_glut"," (Feuertisch Glutbett)"),
            m(g,"lounge_sessel",[x0-0.1,yb-3.6,x0+0.76,yb-2.6],z,"b+",FB),
            m(g,"lounge_sessel",[x0+1.44,yb-3.6,x0+2.3,yb-2.6],z,"b+",FB)]
O=["    # Runde 11b (Nutzer 24.11.2026: Terrassen gemuetlich, Whirlpool besser sichtbar, Outdoor-Kueche): Dachterrassen Top 26-3",
   "    # und 23-3 (Belag +25,34), Balkone Top 24/25 (+18,94); Lage in den freien Flaechen laut EIN S. 14, Projektsystem."]
z=25.34
# Top 23-3: Whirlpool in der Erweiterung zum Hof, Outdoor-Kueche an der Strassenseite, Tafel fuer sechs, Lounge mit Feuertisch
g="ausstattung_top23"
O+=[q(g,[11.07,-12.78,13.18,-12.75],[z,26.18],"aus_holz"," (Whirlpool Verkleidung Teak)"),
    q(g,[11.07,-10.73,13.18,-10.70],[z,26.18],"aus_holz"," (Whirlpool Verkleidung Teak)"),
    q(g,[11.07,-12.75,11.10,-10.73],[z,26.18],"aus_holz"," (Whirlpool Verkleidung Teak)"),
    q(g,[13.15,-12.75,13.18,-10.73],[z,26.18],"aus_holz"," (Whirlpool Verkleidung Teak)"),
    q(g,[11.10,-12.75,13.15,-12.61],[z,26.24],"spa_acryl"," (Whirlpool Schale und Rand)"),
    q(g,[11.10,-10.84,13.15,-10.70],[z,26.24],"spa_acryl"," (Whirlpool Schale und Rand)"),
    q(g,[11.10,-12.61,11.24,-10.84],[z,26.24],"spa_acryl"," (Whirlpool Schale und Rand)"),
    q(g,[13.01,-12.61,13.15,-10.84],[z,26.24],"spa_acryl"," (Whirlpool Schale und Rand)"),
    q(g,[11.24,-12.61,13.01,-10.84],[z,25.62],"spa_acryl"," (Whirlpool Becken)"),
    q(g,[11.24,-12.61,11.70,-10.84],[25.62,25.92],"spa_acryl"," (Whirlpool Sitzbank)"),
    q(g,[11.24,-12.61,13.01,-10.84],[26.06,26.08],"aus_wasser"," (Wasserflaeche)"),
    q(g,[11.75,-10.70,12.55,-10.42],[z,25.62],"aus_holz"," (Stufe Teak)")]
O+=kuebel(g,(13.0,-10.05),z)
O+=[q(g,[14.60,-6.40,17.40,-5.75],[z,26.22],"aus_stein_dunkel"," (Outdoor-Kueche Korpus Stein anthrazit)"),
    q(g,[14.55,-6.45,17.45,-5.72],[26.22,26.27],"aus_stein_hell"," (Outdoor-Kueche Steinplatte)"),
    q(g,[16.45,-6.25,16.95,-5.88],[26.265,26.275],"nb_metall"," (Spuele)"),
    m(g,"grill_einbau",[15.10,-6.38,15.68,-5.80],[26.27,26.72],"b-",", skalierung: frei")]
O+=[q(g,[14.10,-9.15,17.10,-6.85],[z,z+0.012],"aus_teppich"," (Outdoor-Teppich)"),
    m(g,"esstisch_aussen",[14.40,-8.45,16.80,-7.55],[z,26.11],"b+",", skalierung: frei")]
for yy,v in ((-7.30,"b-"),(-8.70,"b+")):
    for xx in (14.95,15.60,16.25):
        O.append(m(g,"esstuhl_aussen",[xx-0.24,yy-0.24,xx+0.24,yy+0.24],[z,26.21],v,", skalierung: hoehe"+FB))
O+=lounge(g,11.30,-5.95,z)
O+=kuebel(g,(17.85,-8.35),z,"olivenbaum",2.4)
# Top 26-3: Lounge mit Feuertisch, Tafel fuer vier, Olivenbaeume
g="ausstattung_top26"
O+=lounge(g,1.80,-5.95,z)
O+=[m(g,"esstisch_aussen",[5.25,-9.30,6.15,-7.70],[z,26.11],"a+",", skalierung: frei")]
for xx,v in ((4.90,"a+"),(6.50,"a-")):
    for yy in (-8.10,-8.90):
        O.append(m(g,"esstuhl_aussen",[xx-0.24,yy-0.24,xx+0.24,yy+0.24],[z,26.21],v,", skalierung: hoehe"+FB))
O+=kuebel(g,(6.55,-6.05),z)+kuebel(g,(1.45,-10.05),z,"olivenbaum",2.2)
# Balkone Top 24/25: zwei Sessel mit Beistelltisch auf Teppich, Olivenbaum, Pflanzen
zb=18.94
for g,xa,xo in (("ausstattung_top24",10.70,10.55),("ausstattung_top25",6.90,9.75)):
    O+=[q(g,[xa-0.2,-17.15,xa+2.65,-15.60],[zb,zb+0.012],"aus_teppich"," (Outdoor-Teppich)"),
        m(g,"lounge_sessel",[xa,-16.9,xa+0.86,-15.9],zb,"a+",FB),
        m(g,"lounge_sessel",[xa+1.6,-16.9,xa+2.46,-15.9],zb,"a-",FB),
        m(g,"couchtisch_rund",[xa+1.0,-16.68,xa+1.46,-16.22],[zb,zb+0.42],"b-",", skalierung: frei")]
    O+=kuebel(g,(xo,-15.40),zb)
    O.append(m(g,"zimmerpflanze_klein",[xa+2.75,-17.2,xa+3.35,-16.6],[zb,zb+0.85],"b+",", skalierung: frei, klasse: vegetation"))
t=t[:s]+O+t[e+1:]
# Materialien
i=next(k for k,l in enumerate(t) if l.strip().startswith("aus_kuebel:"))
t.insert(i+1,"\n".join([
 "    aus_teppich: {color: \"#CFC6B8\", art: einfach, rough: 0.95, quelle: \"Ausstattung Runde 11b\"}",
 "    aus_stein_dunkel: {color: \"#3D3C3A\", art: einfach, rough: 0.6, quelle: \"Ausstattung Runde 11b\"}",
 "    aus_stein_hell: {color: \"#DCD7CE\", art: einfach, rough: 0.3, quelle: \"Ausstattung Runde 11b\"}",
 "    aus_glut: {color: \"#2A2624\", art: einfach, rough: 0.8, quelle: \"Ausstattung Runde 11b\"}",
 "    spa_acryl: {color: \"#E8ECEC\", art: einfach, rough: 0.15, quelle: \"Ausstattung Runde 11b, Whirlpool\"}",
 "    aus_wasser: {color: \"#7FB9C3\", art: glas, rough: 0.02, quelle: \"Ausstattung Runde 11b, Wasser im Whirlpool\"}"]))
# Kameras: weit aussen
R={"  dachterrasse_stadt:":"  dachterrasse_stadt: {pos: [6.82, -10.32, 26.92], target: [-30.0, 75.0, 22.0], lens: 20, vertical: true}   # Runde 11b: aeusserste Ecke SO der Terrasse 26-3 (vorher 6,4/-10,0), Terrasse wirkt groesser",
   "  dachterrasse_hof:":"  dachterrasse_hof:  {pos: [1.26, -5.80, 26.92], target: [8.0, -32.0, 19.0], lens: 18, vertical: true}   # Runde 11b: aeusserste Ecke NW (Strassenseite), Blick diagonal ueber die Terrasse zum Hof",
   "  dachterrasse_23:":"  dachterrasse_23:  {pos: [18.12, -10.32, 26.92], target: [-19.0, 75.0, 22.0], lens: 20, vertical: true}   # Runde 11b: aeusserste Ecke SO der Terrasse 23-3, Blick ueber Tafel und Gruendach zur Stadt"}
for k,v in R.items():
    j=next(n for n,l in enumerate(t) if l.startswith(k)); t[j]=v
j=next(n for n,l in enumerate(t) if l.startswith("  dachterrasse_23:"))
t.insert(j+1,"  dachterrasse_23_hof: {pos: [18.12, -5.80, 26.92], target: [10.0, -14.8, 24.6], lens: 18, vertical: true}   # Runde 11b: aeusserste Ecke an der Strassenseite, Blick ueber Outdoor-Kueche, Tafel und Lounge zum Whirlpool und zur Hofseite")
open(f,'w').write('\n'.join(t)); print(len(O))
