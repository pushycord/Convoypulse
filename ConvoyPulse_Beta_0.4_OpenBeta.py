# ConvoyPulse | Beta 0.4 Open Beta
# Unofficial community tool; not affiliated with TruckersMP or SCS Software.
# Made with <3 by Pushycord
# Support via Discord-Server: https://discord.gg/maymfd4en
import json, math, os, sys, threading, time, tkinter as tk, webbrowser
from tkinter import ttk, messagebox, simpledialog, filedialog
import requests

APP="ConvoyPulse"
VERSION="Beta 0.4 Open Beta"
API_PROFILE="https://api.truckersmp.com/v2/player/{}"
API_MAP="https://tracker.ets2map.com/v3/fullmap"
SUPPORT_URL="https://discord.gg/maymfd4en"
PRIVACY_NOTICE_VERSION="2026-12-08"
PRIVACY_NOTICE=(
    "ConvoyPulse ruft Live-Positionsdaten von ETS2Map ab und fragt TruckersMP-Profile "
    "anhand von TruckersMP-IDs ab. Dabei können auch Profile anderer angezeigter Fahrer "
    "abgerufen werden. Diese Dienste erhalten technische Verbindungsdaten wie deine IP-Adresse.\n\n"
    "Deine TruckersMP-ID und dein TMP-Name, VTC-Daten, Einstellungen, Freundes- und "
    "Sperrliste sowie der Pfad eines gewählten Hintergrundbildes werden lokal unter "
    "%APPDATA%\\ConvoyPulse\\settings.json gespeichert. ConvoyPulse lädt diese Datei "
    "nicht zum Projektbetreiber hoch.\n\n"
    "Bitte teile die settings.json nicht und entferne IDs/Namen aus Screenshots, "
    "wenn du einen Fehler meldest."
)
DATA_DIR=os.path.join(os.environ.get("APPDATA",os.path.expanduser("~")),APP)
CONFIG=os.path.join(DATA_DIR,"settings.json")
DATA_DIR_ERROR=None
try:
    os.makedirs(DATA_DIR,exist_ok=True)
except OSError as exc:
    DATA_DIR_ERROR=exc
DEFAULT={"tmp_id":"","tmp_name":"","language":"Deutsch","mode":"Public","server_id":2,
         "rows":5,"name_display":"Nickname + TMP-Name","show_vtc":True,"show_city":True,
         "show_distance":True,"background":"","autostart":False,"always_on_top":True,"friends":[],"blocked":[],
         "vtc_id":0,"vtc_tag":"","privacy_notice_accepted":False,"privacy_notice_version":""}
try:
    with open(CONFIG,encoding="utf-8") as f: cfg={**DEFAULT,**json.load(f)}
except Exception: cfg=DEFAULT.copy()
if not isinstance(cfg.get("friends"),list): cfg["friends"]=[]
if not isinstance(cfg.get("blocked"),list): cfg["blocked"]=[]
cfg["blocked"]=[u for u in cfg["blocked"] if isinstance(u,dict) and str(u.get("id","")).isdigit()]
def safe_int(value,default):
    try:
        return int(value)
    except (TypeError,ValueError):
        return default

cfg["rows"]=max(1,min(20,safe_int(cfg.get("rows"),5)))
cfg["server_id"]=safe_int(cfg.get("server_id"),2)
cfg["vtc_id"]=safe_int(cfg.get("vtc_id"),0)
http=requests.Session()
http.headers["User-Agent"]=f"ConvoyPulse/{VERSION.split()[1]} hobby project"
cache={}
CITIES=[("Calais",-30243,-4985.64),("Dover",-33321.9,-7884.36),("London",-39546.9,-11564.2),("Lille",-26495.9,-2483.4),
("Brüssel",-21853.1,-2960.22),("Antwerpen",-21215.1,-5293.52),("Rotterdam",-20156,-9135.8),("Amsterdam",-18598.7,-11736.2),
("Duisburg",-12913.6,-6170.93),("Düsseldorf",-13377.2,-4399.6),("Köln",-13150.8,-2732.75),("Dortmund",-10270.5,-5598.41),
("Frankfurt",-6112.34,2633.59),("Mannheim",-7751.22,6075.05),("Stuttgart",-4957.84,10047),("München",3179.07,14133),
("Nürnberg",1987.47,6221.02),("Hannover",-1928.93,-8916.4),("Hamburg",83.6914,-16704.2),("Bremen",-4919.98,-14099.2),
("Berlin",10343,-9903.56),("Leipzig",7238.62,-3384.61),("Dresden",12411.8,-1606.27),("Prag",14299.7,3978.97),
("Wien",21298.3,14215.5),("Salzburg",9075.84,16564.5),("Innsbruck",2250.09,19214.1),("Zürich",-8473.81,17968.5),
("Mailand",-6616.31,28982.8),("Paris",-30494.9,6998.41),("Lyon",-23869.8,25892.3),("Warschau",37353.6,-9467.43),
("Posen",22863.4,-9112.2),("Kopenhagen",7430.59,-27923),("Oslo",4390.91,-53410.5),("Stockholm",24747.3,-47131.9)]

def save():
    try:
        with open(CONFIG,"w",encoding="utf-8") as f:
            json.dump(cfg,f,ensure_ascii=False,indent=2)
        return True
    except (OSError,TypeError,ValueError) as exc:
        print(f"Einstellungen konnten nicht gespeichert werden: {exc}",file=sys.stderr)
        return False

def profile(pid):
    now=time.time()
    if str(pid) in cache and now-cache[str(pid)][0]<900: return cache[str(pid)][1]
    try:
        r=http.get(API_PROFILE.format(int(pid)),timeout=8); r.raise_for_status()
        j=r.json()
        result=j.get("response") if not j.get("error") else None
        if isinstance(result,dict): cache[str(pid)]=(now,result); return result
    except Exception: pass
    return None

def live_data():
    try:
        r=http.get(API_MAP,timeout=10); r.raise_for_status()
        d=r.json().get("Data",[])
        return d if isinstance(d,list) else None
    except Exception: return None

def city(x,z):
    n,d="Unbekannt",float("inf")
    for name,sx,sz in CITIES:
        q=math.hypot(x-sx,z-sz)
        if q<d: n,d=name,q
    return n if d<1500 else "bei "+n

def autostart_command():
    if getattr(sys,"frozen",False):
        return f'"{os.path.abspath(sys.executable)}"'
    python=os.path.join(os.path.dirname(sys.executable),"pythonw.exe")
    if not os.path.isfile(python):
        python=sys.executable
    return f'"{os.path.abspath(python)}" "{os.path.abspath(__file__)}"'

def autostart(enable):
    if os.name!="nt": return False
    try:
        import winreg
        key=r"Software\Microsoft\Windows\CurrentVersion\Run"
        with winreg.CreateKeyEx(winreg.HKEY_CURRENT_USER,key,0,winreg.KEY_SET_VALUE) as k:
            if enable:
                winreg.SetValueEx(k,APP,0,winreg.REG_SZ,autostart_command())
            else:
                try:
                    winreg.DeleteValue(k,APP)
                except FileNotFoundError:
                    pass
        return True
    except OSError as exc:
        print(f"Autostart konnte nicht aktualisiert werden: {exc}",file=sys.stderr)
        return False

class App:
    def __init__(self,root):
        self.root=root; self.alive=True; self.results=[]; self.bg=None
        self.refresh_job=None; self.fetch_lock=threading.Lock()
        root.title(f"{APP} {VERSION}"); root.geometry("620x450+80+80")
        root.minsize(520,360); root.configure(bg="#171b24")
        root.attributes("-topmost",bool(cfg.get("always_on_top",True)))
        self.build(); self.apply_bg(); root.protocol("WM_DELETE_WINDOW",self.close)
        if cfg.get("autostart",False): autostart(True)
        self.refresh()
        if not cfg.get("tmp_id"): root.after(500,self.wizard)

    def build(self):
        h=tk.Frame(self.root,bg="#1769aa",padx=12,pady=9); h.pack(fill="x")
        tk.Label(h,text="🚛 ConvoyPulse",bg="#1769aa",fg="white",font=("Segoe UI",15,"bold")).pack(side="left")
        tk.Label(h,text=VERSION,bg="#1769aa",fg="white").pack(side="right")
        bar=tk.Frame(self.root,bg="#202735",padx=8,pady=7); bar.pack(fill="x")
        tk.Label(bar,text="Modus:",bg="#202735",fg="white").pack(side="left")
        self.mode=tk.StringVar(value=cfg.get("mode","Public"))
        c=ttk.Combobox(bar,textvariable=self.mode,values=["Public","Spedition","Freunde"],state="readonly",width=13)
        c.pack(side="left",padx=6); c.bind("<<ComboboxSelected>>",self.mode_changed)
        tk.Button(bar,text="Fahrer verwalten",command=self.friends,bg="#34445c",fg="white").pack(side="left",padx=4)
        tk.Button(bar,text="Einstellungen",command=self.settings,bg="#34445c",fg="white").pack(side="right",padx=4)
        self.status=tk.Label(self.root,text="Lade ...",bg="#171b24",fg="#9fb3c8",anchor="w",padx=12,pady=8); self.status.pack(fill="x")
        list_area=tk.Frame(self.root,bg="#171b24"); list_area.pack(fill="both",expand=True)
        self.list_canvas=tk.Canvas(list_area,bg="#171b24",highlightthickness=0)
        scrollbar=ttk.Scrollbar(list_area,orient="vertical",command=self.list_canvas.yview)
        self.list_canvas.configure(yscrollcommand=scrollbar.set)
        self.list_canvas.pack(side="left",fill="both",expand=True)
        scrollbar.pack(side="right",fill="y")
        self.rows=tk.Frame(self.list_canvas,bg="#171b24",padx=10)
        self.rows_window=self.list_canvas.create_window((0,0),window=self.rows,anchor="nw")
        self.rows.bind("<Configure>",lambda _event:self.list_canvas.configure(
            scrollregion=self.list_canvas.bbox("all")))
        self.list_canvas.bind("<Configure>",lambda event:self.list_canvas.itemconfigure(
            self.rows_window,width=event.width))
        foot=tk.Frame(self.root,bg="#171b24",padx=10,pady=6); foot.pack(fill="x")
        foot_top=tk.Frame(foot,bg="#171b24"); foot_top.pack(fill="x")
        tk.Label(foot_top,text="ConvoyPulse | Unofficial community tool | Made with <3 by Pushycord",
                 bg="#171b24",fg="#728096").pack(side="left")
        tk.Button(foot_top,text="Aktualisieren",command=self.refresh,bg="#1769aa",fg="white").pack(side="right")
        support=tk.Label(foot,text=f"Support via Discord-Server: {SUPPORT_URL}",bg="#171b24",fg="#90cdf4",
                         cursor="hand2",font=("Segoe UI",8,"underline"),anchor="w")
        support.pack(fill="x")
        support.bind("<Button-1>",lambda _event:self.open_support_server())

    def apply_bg(self):
        path=cfg.get("background")
        if path and os.path.isfile(path):
            try:
                from PIL import Image,ImageTk
                im=Image.open(path).convert("RGB"); im.thumbnail((1000,800)); self.bg=ImageTk.PhotoImage(im)
                self.bg_label=tk.Label(self.rows,image=self.bg,bg="#171b24"); self.bg_label.place(relwidth=1,relheight=1); self.bg_label.lower()
            except Exception: pass

    def wizard(self):
        messagebox.showinfo("Willkommen",f"Willkommen bei ConvoyPulse {VERSION}. Wir richten das Programm ein.")
        tid=simpledialog.askstring("Einrichtung 1/2","Deine TruckersMP-ID (nur Zahlen):",parent=self.root)
        if not tid or not tid.strip().isdigit(): return
        prof=profile(tid.strip())
        if not prof:
            messagebox.showerror("TruckersMP","Profil nicht gefunden oder TMP-API nicht erreichbar. Du kannst es später in den Einstellungen erneut versuchen."); return
        name=prof.get("name","Unbekannt")
        if not messagebox.askyesno("Namensprüfung",f"Gefundener TMP-Name:\n\n{name}\n\nIst das dein Account?"): return
        cfg["tmp_id"]=tid.strip(); cfg["tmp_name"]=name
        vtc=prof.get("vtc") or {}; cfg["vtc_id"]=vtc.get("id",0) or 0; cfg["vtc_tag"]=vtc.get("tag","") or ""
        lang=simpledialog.askstring("Einrichtung 2/2","Sprache (Deutsch oder English):",initialvalue="Deutsch",parent=self.root)
        cfg["language"]="English" if lang and lang.lower().startswith("en") else "Deutsch"
        save(); self.status.config(text=f"Eingerichtet als {name} (ID {tid})"); self.refresh()

    def mode_changed(self,_=None): cfg["mode"]=self.mode.get(); save(); self.refresh()

    def friends(self):
        w=tk.Toplevel(self.root); w.title("Fahrerverwaltung"); w.geometry("490x360"); w.configure(bg="#171b24")
        tk.Label(w,text="Gespeicherte Fahrer",bg="#171b24",fg="white",font=("Segoe UI",13,"bold")).pack(pady=8)
        lb=tk.Listbox(w,bg="#252c39",fg="white",selectbackground="#1769aa"); lb.pack(fill="both",expand=True,padx=12,pady=6)
        def refill():
            lb.delete(0,"end")
            for f in cfg["friends"]: lb.insert("end",f'{f.get("nickname","")} | {f.get("tmp_name","")} | ID {f.get("id")}')
        def add():
            tid=simpledialog.askstring("Fahrer hinzufügen","TruckersMP-ID:",parent=w)
            if not tid or not tid.strip().isdigit(): return
            p=profile(tid.strip())
            if not p: messagebox.showerror("TMP-Profil","Profil nicht gefunden oder API nicht erreichbar.",parent=w); return
            nick=simpledialog.askstring("Nickname","Dein eigener Nickname:",initialvalue=p.get("name",""),parent=w)
            if nick is None: return
            cfg["friends"]=[x for x in cfg["friends"] if str(x.get("id"))!=tid.strip()]
            cfg["friends"].append({"id":tid.strip(),"nickname":nick.strip(),"tmp_name":p.get("name","")})
            save(); refill()
        def delete():
            sel=lb.curselection()
            if sel:
                tid=str(cfg["friends"][sel[0]].get("id")); cfg["friends"]=[x for x in cfg["friends"] if str(x.get("id"))!=tid]; save(); refill()
        b=tk.Frame(w,bg="#171b24"); b.pack(fill="x",padx=12,pady=8)
        tk.Button(b,text="+ Hinzufügen",command=add,bg="#1769aa",fg="white").pack(side="left")
        tk.Button(b,text="Ausgewählten löschen",command=delete,bg="#34445c",fg="white").pack(side="right")
        refill()

    def blocked_users(self):
        w=tk.Toplevel(self.root); w.title("Blockierte Benutzer"); w.geometry("420x320"); w.configure(bg="#171b24")
        tk.Label(w,text="Blockierte Benutzer",bg="#171b24",fg="white",font=("Segoe UI",13,"bold")).pack(pady=8)
        lb=tk.Listbox(w,bg="#252c39",fg="white",selectbackground="#1769aa")
        lb.pack(fill="both",expand=True,padx=12,pady=6)
        def refill():
            lb.delete(0,"end")
            for user in cfg["blocked"]:
                lb.insert("end",f'{user.get("name","Unbekannt")} | ID {user.get("id")}')
        def unblock():
            sel=lb.curselection()
            if not sel: return
            previous=cfg["blocked"]
            cfg["blocked"]=[u for i,u in enumerate(previous) if i!=sel[0]]
            if not save():
                cfg["blocked"]=previous
                messagebox.showerror("Speichern","Die Änderung konnte nicht gespeichert werden.",parent=w)
                return
            refill()
            self.refresh()
        tk.Button(w,text="Ausgewählten Benutzer freigeben",command=unblock,bg="#34445c",fg="white").pack(pady=8)
        refill()

    def settings(self):
        w=tk.Toplevel(self.root); w.title("Einstellungen"); w.geometry("450x520"); w.configure(bg="#171b24")
        tk.Label(w,text="Einstellungen",bg="#171b24",fg="white",font=("Segoe UI",14,"bold")).pack(pady=8)
        body=tk.Frame(w,bg="#171b24"); body.pack(fill="both",expand=True,padx=16)
        tk.Label(body,text="Namensanzeige",bg="#171b24",fg="white").pack(anchor="w")
        nv=tk.StringVar(value=cfg.get("name_display","Nickname + TMP-Name"))
        ttk.Combobox(body,textvariable=nv,state="readonly",values=["Nur Nickname","Nickname + TMP-Name","Nur TMP-Name"]).pack(fill="x")
        rv=tk.IntVar(value=safe_int(cfg.get("rows"),5))
        tk.Label(body,text="Fahrerzeilen (1–20)",bg="#171b24",fg="white").pack(anchor="w",pady=(8,0))
        tk.Spinbox(body,from_=1,to=20,textvariable=rv,width=5).pack(anchor="w")
        vv=tk.BooleanVar(value=cfg.get("show_vtc",True)); cv=tk.BooleanVar(value=cfg.get("show_city",True))
        dv=tk.BooleanVar(value=cfg.get("show_distance",True)); av=tk.BooleanVar(value=cfg.get("autostart",False))
        tv=tk.BooleanVar(value=cfg.get("always_on_top",True))
        for label,var in [("Speditions-Tag anzeigen",vv),("Stadt anzeigen",cv),("Entfernung anzeigen",dv),
                          ("Mit Windows starten (Autostart)",av),("Fenster immer im Vordergrund",tv)]:
            tk.Checkbutton(body,text=label,variable=var,bg="#171b24",fg="white",selectcolor="#252c39",activebackground="#171b24").pack(anchor="w",pady=3)
        def bgpick():
            path=filedialog.askopenfilename(parent=w,filetypes=[("Bilder","*.png *.jpg *.jpeg *.bmp *.gif")])
            if path: cfg["background"]=path; save(); messagebox.showinfo("Hintergrund","Gespeichert. Nach Neustart sichtbar.",parent=w)
        tk.Button(body,text="Eigenen Hintergrund auswählen",command=bgpick,bg="#34445c",fg="white").pack(anchor="w",pady=8)
        tk.Button(body,text="Blockierte Benutzer verwalten",command=self.blocked_users,bg="#34445c",fg="white").pack(anchor="w",pady=4)
        tk.Button(body,text="Datenschutzhinweise anzeigen",command=self.show_privacy_notice,
                  bg="#34445c",fg="white").pack(anchor="w",pady=5)
        tk.Label(body,text="Beta-Hinweise und ausführlicher Datenschutz: README.md\n"
                 "ConvoyPulse ist kein offizielles TMP- oder SCS-Produkt.",
                 bg="#171b24",fg="#9fb3c8",justify="left").pack(anchor="w",pady=4)
        def commit():
            try:
                rows=max(1,min(20,safe_int(rv.get(),5)))
            except tk.TclError:
                rows=5
            cfg.update(name_display=nv.get(),rows=rows,show_vtc=vv.get(),show_city=cv.get(),
                       show_distance=dv.get(),autostart=av.get(),always_on_top=tv.get())
            if not save():
                messagebox.showerror("Speichern","Die Einstellungen konnten nicht gespeichert werden.",parent=w)
                return
            autostart(cfg["autostart"])
            self.root.attributes("-topmost",cfg["always_on_top"])
            w.destroy(); self.refresh()
        tk.Button(w,text="Speichern",command=commit,bg="#1769aa",fg="white").pack(pady=8)

    def refresh(self):
        if not self.alive: return
        if self.refresh_job is not None:
            self.root.after_cancel(self.refresh_job)
        self.status.config(text="Aktualisiere Live-Daten ...")
        if self.fetch_lock.acquire(blocking=False):
            threading.Thread(target=self.fetch,daemon=True).start()
        self.refresh_job=self.root.after(8000,self.refresh)

    def fetch(self):
        try:
            data=live_data()
            if data is None:
                self.root.after(0,lambda:self.show_error("Live-Karte nicht erreichbar. Die ETS2Map-API kann ausgefallen sein.")); return
            sid=safe_int(cfg.get("server_id"),2)
            blockedids={str(u.get("id")) for u in cfg.get("blocked",[])}
            online=[p for p in data if p.get("ServerId")==sid and str(p.get("MpId","")) not in blockedids]
            own=next((p for p in online if str(p.get("MpId",""))==str(cfg.get("tmp_id",""))),None)
            friendids={str(f.get("id")) for f in cfg.get("friends",[])}
            mode=cfg.get("mode","Public"); myvtc=safe_int(cfg.get("vtc_id"),0); out=[]
            for p in online:
                pid=str(p.get("MpId",""))
                if not pid or pid==str(cfg.get("tmp_id","")): continue
                if mode=="Freunde" and pid not in friendids: continue
                if mode=="Spedition":
                    pr=profile(pid); pv=(pr or {}).get("vtc") or {}
                    player_vtc=safe_int(pv.get("id"),0)
                    if not myvtc or player_vtc!=myvtc: continue
                try:
                    x,z=float(p["X"]),float(p["Y"])
                    km=round(math.hypot(x-float(own["X"]),z-float(own["Y"]))/1000*19,1) if own else None
                    pr=profile(pid) if cfg.get("show_vtc") else None
                    vtc=(pr or {}).get("vtc") or {}
                    raw=p.get("Name") or "ID "+pid
                    fr=next((f for f in cfg.get("friends",[]) if str(f.get("id"))==pid),{})
                    nick=fr.get("nickname") or raw; nd=cfg.get("name_display")
                    name=nick if nd=="Nur Nickname" else raw if nd=="Nur TMP-Name" else (nick if nick==raw else f"{nick} ({raw})")
                    out.append({"id":pid,"name":name,"km":km,"city":city(x,z),"tag":vtc.get("tag","") if cfg.get("show_vtc") else ""})
                except (ValueError,TypeError,KeyError): continue
            if own: out.sort(key=lambda a:a["km"] if a["km"] is not None else 1e9)
            self.results=out[:safe_int(cfg.get("rows"),5)]
            self.root.after(0,self.render)
        except Exception as exc:
            print(f"Live-Daten konnten nicht verarbeitet werden: {exc}",file=sys.stderr)
            self.root.after(0,lambda:self.show_error("Live-Daten konnten nicht verarbeitet werden. Bitte versuche es erneut."))
        finally:
            self.fetch_lock.release()

    def show_error(self,msg):
        self.status.config(text=msg,fg="#ff9999")
        for x in self.rows.winfo_children():
            if x is not getattr(self,"bg_label",None): x.destroy()

    def render(self):
        if not self.alive: return
        blockedids={str(u.get("id")) for u in cfg.get("blocked",[])}
        self.results=[p for p in self.results if str(p.get("id")) not in blockedids]
        for x in self.rows.winfo_children():
            if x is not getattr(self,"bg_label",None): x.destroy()
        self.status.config(text=f"{cfg.get('mode')} • Server {cfg.get('server_id')} • {len(self.results)} Fahrer",fg="#9fb3c8")
        if not self.results:
            tk.Label(self.rows,text="Keine passenden Fahrer online oder keine Live-Daten.",bg="#202735",fg="white",padx=10,pady=12).pack(fill="x",pady=4); return
        for i,p in enumerate(self.results,1):
            row=tk.Frame(self.rows,bg="#252c39",padx=8,pady=7); row.pack(fill="x",pady=3)
            label=p["name"]+(f' [{p["tag"]}]' if p["tag"] else "")
            name_label=tk.Label(row,text=f"{i}. {label}",bg="#252c39",fg="white",font=("Segoe UI",9,"bold"))
            name_label.pack(side="left")
            if cfg.get("mode")=="Public":
                name_label.bind("<Button-3>",lambda event,player=p:self.player_menu(event,player))
            detail=[]
            if cfg.get("show_distance"): detail.append(f'{p["km"]} km' if p["km"] is not None else "? km")
            if cfg.get("show_city"): detail.append(p["city"])
            tk.Label(row,text=" • ".join(detail),bg="#252c39",fg="#90cdf4").pack(side="right")

    def player_menu(self,event,player):
        pid=str(player["id"])
        name=player["name"]
        menu=tk.Menu(self.root,tearoff=0)
        menu.add_command(label="Nicht mehr anzeigen",command=lambda:self.block_player(pid,name))
        friend=next((f for f in cfg["friends"] if str(f.get("id"))==pid),None)
        if friend:
            menu.add_command(label="Aus Freunden entfernen",command=lambda:self.remove_friend(pid))
        else:
            menu.add_command(label="Zu Freunden hinzufügen",command=lambda:self.add_friend_from_list(pid,name))
        menu.add_command(label="TMP-Seite öffnen",command=lambda:self.open_tmp_profile(pid))
        try:
            menu.tk_popup(event.x_root,event.y_root)
        finally:
            menu.grab_release()

    def update_user_list(self,key,updated):
        previous=cfg[key]
        cfg[key]=updated
        if save():
            return True
        cfg[key]=previous
        messagebox.showerror("Speichern","Die Änderung konnte nicht gespeichert werden.",parent=self.root)
        return False

    def block_player(self,pid,name):
        blocked=[u for u in cfg["blocked"] if str(u.get("id"))!=pid]
        blocked.append({"id":pid,"name":name})
        if self.update_user_list("blocked",blocked):
            self.refresh()

    def add_friend_from_list(self,pid,name):
        friends=[f for f in cfg["friends"] if str(f.get("id"))!=pid]
        friends.append({"id":pid,"nickname":name,"tmp_name":name})
        if self.update_user_list("friends",friends):
            self.refresh()

    def remove_friend(self,pid):
        friends=[f for f in cfg["friends"] if str(f.get("id"))!=pid]
        if self.update_user_list("friends",friends):
            self.refresh()

    def open_external_url(self,url,description):
        try:
            if os.name=="nt":
                import ctypes
                from ctypes import wintypes
                execute=ctypes.WinDLL("shell32",use_last_error=True).ShellExecuteW
                execute.argtypes=[wintypes.HWND,wintypes.LPCWSTR,wintypes.LPCWSTR,
                                  wintypes.LPCWSTR,wintypes.LPCWSTR,ctypes.c_int]
                execute.restype=ctypes.c_void_p
                result=execute(None,"open",url,None,None,4)
                if int(result or 0)<=32:
                    raise OSError(f"ShellExecuteW-Fehlercode {int(result or 0)}")
            elif not webbrowser.open(url,new=2,autoraise=False):
                raise webbrowser.Error("Der Standardbrowser konnte nicht geöffnet werden.")
        except (OSError,webbrowser.Error) as exc:
            messagebox.showerror("Browser",f"{description} konnte nicht geöffnet werden:\n{exc}",parent=self.root)

    def open_tmp_profile(self,pid):
        self.open_external_url(f"https://truckersmp.com/user/{pid}","Das TMP-Profil")

    def open_support_server(self):
        self.open_external_url(SUPPORT_URL,"Der Discord-Support-Server")

    def show_privacy_notice(self):
        messagebox.showinfo("Datenschutzhinweise",PRIVACY_NOTICE,parent=self.root)

    def close(self):
        if messagebox.askyesno("ConvoyPulse beenden","Möchtest du ConvoyPulse wirklich schließen?"):
            self.alive=False
            if self.refresh_job is not None:
                self.root.after_cancel(self.refresh_job)
                self.refresh_job=None
            self.root.destroy()

if __name__=="__main__":
    root=tk.Tk()
    root.withdraw()
    if DATA_DIR_ERROR is not None:
        messagebox.showerror(
            "Speicherort nicht verfügbar",
            f"Der Einstellungsordner kann nicht erstellt werden:\n{DATA_DIR}\n\n{DATA_DIR_ERROR}",
            parent=root)
        root.destroy()
        sys.exit(1)
    if cfg.get("privacy_notice_version") != PRIVACY_NOTICE_VERSION:
        accepted=messagebox.askyesno(
            "Datenschutzhinweis",
            PRIVACY_NOTICE+"\n\nMöchtest du fortfahren?",
            parent=root)
        if not accepted:
            root.destroy()
            sys.exit(0)
        cfg["privacy_notice_accepted"]=True
        cfg["privacy_notice_version"]=PRIVACY_NOTICE_VERSION
        if not save():
            messagebox.showwarning(
                "Einstellungen",
                "Die Zustimmung konnte nicht gespeichert werden. "
                "Der Hinweis erscheint beim nächsten Start erneut.",
                parent=root)
    root.deiconify()
    app=App(root)
    root.mainloop()
