# Genera index.html. Para cambiar un enlace: editar REDES y correr este archivo.
# En videos.json: fecha = cuando sale en YouTube; salio = cuando salio en TikTok (si falta, manda fecha);
# tiktok e instagram = clave de su enlace. TikTok es el destino principal; sin el, se usa YouTube.
# Con --revisar busca antes los videos nuevos del canal de YouTube.
from pathlib import Path
import json,re,sys,time,hashlib,base64,urllib.request,urllib.error
import xml.etree.ElementTree as ET
from datetime import datetime,timezone,timedelta
YT="M23.498 6.186a3.016 3.016 0 0 0-2.122-2.136C19.505 3.545 12 3.545 12 3.545s-7.505 0-9.377.505A3.017 3.017 0 0 0 .502 6.186C0 8.07 0 12 0 12s0 3.93.502 5.814a3.016 3.016 0 0 0 2.122 2.136c1.871.505 9.376.505 9.376.505s7.505 0 9.377-.505a3.015 3.015 0 0 0 2.122-2.136C24 15.93 24 12 24 12s0-3.93-.502-5.814zM9.545 15.568V8.432L15.818 12l-6.273 3.568z"
TT="M12.525.02c1.31-.02 2.61-.01 3.91-.02.08 1.53.63 3.09 1.75 4.17 1.12 1.11 2.7 1.62 4.24 1.79v4.03c-1.44-.05-2.89-.35-4.2-.97-.57-.26-1.1-.59-1.62-.93-.01 2.92.01 5.84-.02 8.75-.08 1.4-.54 2.79-1.35 3.94-1.31 1.92-3.58 3.17-5.91 3.21-1.43.08-2.86-.31-4.08-1.03-2.02-1.19-3.44-3.37-3.65-5.71-.02-.5-.03-1-.01-1.49.18-1.9 1.12-3.72 2.58-4.96 1.66-1.44 3.98-2.13 6.15-1.72.02 1.48-.04 2.96-.04 4.44-.99-.32-2.15-.23-3.02.37-.63.41-1.11 1.04-1.36 1.75-.21.51-.15 1.07-.14 1.61.24 1.64 1.82 3.02 3.5 2.87 1.12-.01 2.19-.66 2.77-1.61.19-.33.4-.67.41-1.06.1-1.79.06-3.57.07-5.36.01-4.03-.01-8.05.02-12.07z"
KI="M1.333 0h8v5.333H12V2.667h2.667V0h8v8H20v2.667h-2.667v2.666H20V16h2.667v8h-8v-2.667H12v-2.666H9.333V24h-8Z"
FB="M9.101 23.691v-7.98H6.627v-3.667h2.474v-1.58c0-4.085 1.848-5.978 5.858-5.978.401 0 .955.042 1.468.103a8.68 8.68 0 0 1 1.141.195v3.325a8.623 8.623 0 0 0-.653-.036 26.805 26.805 0 0 0-.733-.009c-.707 0-1.259.096-1.675.309a1.686 1.686 0 0 0-.679.622c-.258.42-.374.995-.374 1.752v1.297h3.919l-.386 2.103-.287 1.564h-3.246v8.245C19.396 23.238 24 18.179 24 12.044c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.628 3.874 10.35 9.101 11.647Z"
IG="M7 0h10a7 7 0 0 1 7 7v10a7 7 0 0 1-7 7H7a7 7 0 0 1-7-7V7a7 7 0 0 1 7-7zm0 2.2A4.8 4.8 0 0 0 2.2 7v10A4.8 4.8 0 0 0 7 21.800h10a4.800 4.800 0 0 0 4.800-4.800V7A4.800 4.800 0 0 0 17 2.200zM12 5.800a6.200 6.200 0 1 1 0 12.400a6.200 6.200 0 0 1 0-12.400zm0 2.200a4 4 0 1 0 0 8a4 4 0 0 0 0-8zM18.400 4.100a1.500 1.500 0 1 1 0 3a1.500 1.500 0 0 1 0-3z"
DC="M20.317 4.3698a19.7913 19.7913 0 00-4.8851-1.5152.0741.0741 0 00-.0785.0371c-.211.3753-.4447.8648-.6083 1.2495-1.8447-.2762-3.68-.2762-5.4868 0-.1636-.3933-.4058-.8742-.6177-1.2495a.077.077 0 00-.0785-.037 19.7363 19.7363 0 00-4.8852 1.515.0699.0699 0 00-.0321.0277C.5334 9.0458-.319 13.5799.0992 18.0578a.0824.0824 0 00.0312.0561c2.0528 1.5076 4.0413 2.4228 5.9929 3.0294a.0777.0777 0 00.0842-.0276c.4616-.6304.8731-1.2952 1.226-1.9942a.076.076 0 00-.0416-.1057c-.6528-.2476-1.2743-.5495-1.8722-.8923a.077.077 0 01-.0076-.1277c.1258-.0943.2517-.1923.3718-.2914a.0743.0743 0 01.0776-.0105c3.9278 1.7933 8.18 1.7933 12.0614 0a.0739.0739 0 01.0785.0095c.1202.099.246.1981.3728.2924a.077.077 0 01-.0066.1276 12.2986 12.2986 0 01-1.873.8914.0766.0766 0 00-.0407.1067c.3604.698.7719 1.3628 1.225 1.9932a.076.076 0 00.0842.0286c1.961-.6067 3.9495-1.5219 6.0023-3.0294a.077.077 0 00.0313-.0552c.5004-5.177-.8382-9.6739-3.5485-13.6604a.061.061 0 00-.0312-.0286zM8.02 15.3312c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9555-2.4189 2.157-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.9555 2.4189-2.1569 2.4189zm7.9748 0c-1.1825 0-2.1569-1.0857-2.1569-2.419 0-1.3332.9554-2.4189 2.1569-2.4189 1.2108 0 2.1757 1.0952 2.1568 2.419 0 1.3332-.946 2.4189-2.1568 2.4189Z"
DISCORD="https://discord.gg/mvaVNBQcHj"
REDES=[("TikTok","https://www.tiktok.com/@jonstellarr",TT,"Noticias y directos"),
("Kick","https://kick.com/jonstellar",KI,"Juega conmigo en vivo"),
("YouTube","https://www.youtube.com/@jonstellarr",YT,"Canal nuevo"),
("Instagram","https://www.instagram.com/jon.stellarr",IG,"Reels e historias"),
("Facebook","https://www.facebook.com/jon.stellarr",FB,"Los videos en tu muro")]
ic=lambda d:f'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill-rule="evenodd" d="{d}"/></svg>'
filas="\n".join(f'<li><a class="fila" href="{u}" target="_blank" rel="noopener noreferrer">{ic(d)}<b>{n}</b><span>{t}</span></a></li>' for n,u,d,t in REDES)
atajos="".join(f'<a href="{u}" target="_blank" rel="noopener noreferrer" aria-label="{n}">{ic(d)}</a>' for n,u,d in [("Discord",DISCORD,DC)]+[r[:3] for r in REDES])
P=Path(__file__).parent; RAIZ=P.parent; LISTA=P/"videos.json"
CANAL="UCmLgvYFHPZZFwxSEHGuQ_KQ"
videos=json.loads(LISTA.read_text("utf8"))
limpio=lambda t:re.sub(r"\s+"," ",re.sub(r"#\S+|[^\w\s.,:;¿?¡!()…«»'-]","",t)).strip()

nacio=lambda v:datetime.fromisoformat(v.get("salio") or v["fecha"])

def bajar(u,veces=8):
    """YouTube falla a ratos (503): se insiste antes de rendirse."""
    for n in range(veces):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=15) as r: return r.read()
        except OSError as e:
            if n==veces-1 or getattr(e,"code",500)<500: raise
            time.sleep(4)

def lista_canal():
    """Dos direcciones oficiales con la misma lista; se turnan porque cada una falla a ratos."""
    for n in range(24):
        try: return bajar("https://www.youtube.com/feeds/videos.xml?"+("channel_id="+CANAL if n%2==0 else "playlist_id=UU"+CANAL[2:]),1)
        except OSError as e: print("intento",n+1,getattr(e,"code",e)); time.sleep(5)
    sys.exit("YouTube no respondio")

def revisar(xml=None,ahora=None):
    """Lee la lista publica del canal y agrega los videos que falten, con su portada."""
    ns={"a":"http://www.w3.org/2005/Atom","y":"http://www.youtube.com/xml/schemas/2015"}
    ya={v["id"] for v in videos}; ahora=ahora or datetime.now(timezone.utc)
    lista=ET.fromstring(xml or lista_canal()).findall("a:entry",ns)
    sale={e.findtext("y:videoId","",ns):datetime.fromisoformat(e.findtext("a:published","",ns)) for e in lista}
    for v in videos:
        f=datetime.fromisoformat(v["fecha"])
        if v["id"] in sale:
            v.pop("oculto",None)
            if sale[v["id"]]<f-timedelta(minutes=30) and f>ahora: v["fecha"]=sale[v["id"]].isoformat()  # se adelanto en YouTube
        # YouTube solo lista los 15 mas nuevos: los viejos no se juzgan
        elif f<ahora-timedelta(hours=12) and (len(lista)<15 or f>min(sale.values())):
            if not v.get("oculto"): print("::warning::No esta publico en YouTube, se oculta:",v["titulo"])
            v["oculto"]=True
    for e in lista:
        i=e.findtext("y:videoId","",ns)
        if i in ya or not re.fullmatch(r"[\w-]{11}",i): continue
        img=None
        for n in ("oardefault","maxresdefault","hqdefault"):
            try: img=bajar(f"https://i.ytimg.com/vi/{i}/{n}.jpg"); break
            except urllib.error.HTTPError: pass
        if not img: continue
        (RAIZ/"clips"/f"{i}.jpg").write_bytes(img)
        videos.append({"id":i,"fecha":e.findtext("a:published","",ns),"titulo":limpio(e.findtext("a:title","",ns))[:90],"imagen":f"clips/{i}.jpg"}); print("nuevo:",i)
    videos.sort(key=nacio)
    LISTA.write_text(json.dumps(videos,ensure_ascii=False,indent=1),"utf8",newline="\n")
    (P/"revisado.txt").write_text(datetime.now(timezone.utc).strftime("%Y-%m")+"\n",newline="\n")

def vigilar():
    """Falla (y GitHub manda correo) solo si un enlace de verdad ya no existe."""
    mal=[]
    for n,u in (("Discord","https://discord.com/api/v10/invites/"+DISCORD.rsplit("/",1)[1]),("YouTube",dict((r[0],r[1]) for r in REDES)["YouTube"])):
        try: bajar(u)
        except urllib.error.HTTPError as e:
            if e.code==404: mal.append(n)
        except OSError: pass
    if mal: sys.exit("Enlace caido: "+", ".join(mal))
    print("enlaces bien")

if __name__=="__main__":
    if "--vigilar" in sys.argv: vigilar(); sys.exit()
    if "--revisar" in sys.argv: revisar()
    h=(P/"plantilla.html").read_text("utf8").replace("{{FILAS}}",filas).replace("{{ATAJOS}}",atajos).replace("{{DISCORD}}",DISCORD).replace("{{IC_DISCORD}}",ic(DC)).replace("{{IC_TT}}",ic(TT)).replace("{{IC_IG}}",ic(IG)).replace("{{IC_YT}}",ic(YT))
    h=h.replace("{{VIDEOS}}",json.dumps([[v.get("salio") or v["fecha"],"" if v.get("oculto") else v["id"],v["titulo"],v["imagen"],v.get("tiktok",""),v.get("instagram",""),v["fecha"]] for v in sorted(videos,key=nacio) if v.get("tiktok") or not v.get("oculto")],ensure_ascii=False).replace("<","\\u003c"))
    # Solo puede correr ESTE codigo: su huella va en la politica de seguridad.
    js=re.search(r"<script>(.*?)</script>",h,re.S).group(1)
    h=h.replace("{{HUELLA}}","'sha256-"+base64.b64encode(hashlib.sha256(js.encode()).digest()).decode()+"'")
    (RAIZ/"index.html").write_text(h,"utf8",newline="\n");print("listo",len(h))
