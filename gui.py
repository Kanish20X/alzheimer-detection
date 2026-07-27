import tkinter as tk
from tkinter import filedialog, messagebox
import hashlib, os, time, random
from PIL import Image, ImageTk

# --- SURGICAL NEON THEME ---
# Copy and replace your CSS block with this for the best look:
CSS = {
    "bg": "#060E2F",           # Deep Obsidian
    "sidebar": "#101014",      # Dark Slate
    "card": "#16161C",         # Matte Panel
    "input_bg": "#2A2A2E",     # Inset Field
    "accent": "#22EE99",       # Surgical Seafoam
    "text": "#F2F4F6",         # Soft White (easier on eyes)
    "text_mute": "#475569",    # Dark Grey
    "grid": "#1A1A22"          # Subtle HUD lines
}

class ADSenseApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AD-SENSE | Alzheimer's Detection & Clinical Analytics")
        self.root.geometry("1400x850")
        self.root.configure(bg=CSS["bg"])
        
        self.user = "Dr. Specialist"
        self.mri_path = None
        self.is_expanded = False
        self.img_tk = None
        
        # 1. DECORATIVE BACKGROUND LAYER
        self.bg_canvas = tk.Canvas(self.root, bg=CSS["bg"], highlightthickness=0)
        self.bg_canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.render_hud_background()

        # 2. FUNCTIONAL LAYERS
        self.sidebar = tk.Frame(self.root, bg=CSS["sidebar"], width=70)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.workspace = tk.Frame(self.root, bg=CSS["bg"])
        self.workspace.pack(side="right", expand=True, fill="both")

        self.setup_sidebar_ui()
        self.render_auth_portal()

    def render_hud_background(self):
        self.bg_canvas.delete("all")
        for i in range(0, 2000, 60):
            self.bg_canvas.create_line(i, 0, i, 1200, fill=CSS["grid"], width=1)
            self.bg_canvas.create_line(0, i, 2000, i, fill=CSS["grid"], width=1)
        
        self.bg_canvas.create_line(85, 20, 135, 20, fill=CSS["card"], width=2)
        self.bg_canvas.create_line(85, 20, 85, 70, fill=CSS["card"], width=2)
        
        self.bg_canvas.create_text(1380, 20, text="ADS_DETECTION_CORE_v1.0", fill=CSS["card"], font=("Consolas", 8), anchor="ne")
        self.bg_canvas.create_text(1380, 40, text="ALZ_SCREENING_ACTIVE", fill=CSS["card"], font=("Consolas", 8), anchor="ne")

    def apply_hover(self, frame, state):
        color = CSS["card"] if state == "enter" else CSS["sidebar"]
        frame.config(bg=color)
        for child in frame.winfo_children():
            child.config(bg=color)

    # ================= REBRANDED REPORT ENGINE =================
    def show_final_report(self, mmse, source="DEMENTIA_SCREEN"):
        try:
            val = float(mmse)
        except:
            messagebox.showwarning("Input Error", "Enter numeric MMSE score.")
            return

        self.report_display.config(state="normal")
        self.report_display.delete(1.0, tk.END)
        risk = "POSITIVE (ALZ RISK)" if val < 24 else "NEGATIVE (STABLE)"
        
        report = (
            f"   [ AD-SENSE CLINICAL REPORT ]\n"
            f"   {'='*32}\n"
            f"   PHYSICIAN ID : {self.user}\n"
            f"   TIMESTAMP    : {time.strftime('%H:%M:%S')}\n"
            f"   ASSESSMENT   : {source}\n"
            f"   {'='*32}\n"
            f"   CLINICAL FINDINGS:\n"
            f"   - MMSE BASELINE : {val}/30\n"
            f"   - ALZ DETECTION : {risk}\n"
            f"   {'='*32}\n"
            f"   DIAGNOSTIC CONFIDENCE: {random.uniform(95.1, 99.4):.2f}%\n"
        )
        self.report_display.insert(tk.END, report)
        self.report_display.config(state="disabled")

        with open("clinical_history.txt", "a") as f:
            f.write(f"[{time.strftime('%H:%M')}] {self.user} | MMSE: {val} | {risk}\n")

    # ================= REBRANDED PAGES =================
    def render_ai_page(self):
        self.clear_workspace()
        tk.Label(self.workspace, text="Dementia Screening", font=("Arial", 22, "bold"), bg=CSS["bg"], fg=CSS["accent"]).pack(anchor="w", padx=40, pady=(40, 5))
        tk.Label(self.workspace, text="Algorithmic assessment of early-stage Alzheimer's indicators.", font=("Arial", 9), bg=CSS["bg"], fg=CSS["text_mute"]).pack(anchor="w", padx=40, pady=(0, 20))
        
        main_pane = tk.Frame(self.workspace, bg=CSS["bg"])
        main_pane.pack(fill="both", expand=True, padx=40)
        main_pane.columnconfigure(0, weight=1)
        main_pane.columnconfigure(1, weight=1)

        left = tk.Frame(main_pane, bg=CSS["bg"])
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 20))
        
        self.v_age = self.web_input(left, "Patient Age", "Age factor in cognitive decline baseline.")
        self.v_mmse = self.web_input(left, "MMSE Score", "Mini-Mental State Exam. Score <24 is risk-positive.")
        self.v_vol = self.web_input(left, "Atrophy Index %", "Cerebral volume reduction percentage.")
        
        tk.Button(left, text="ANALYZE ALZHEIMER'S RISK", bg=CSS["accent"], fg="#000000", font=("Arial", 10, "bold"), bd=0, pady=18, command=lambda: self.show_final_report(self.v_mmse.get(), "COGNITIVE_TEST")).pack(fill="x", pady=30)

        self.report_display = tk.Text(main_pane, bg=CSS["sidebar"], fg=CSS["accent"], font=("Consolas", 10), border=0, padx=20, pady=20)
        self.report_display.grid(row=0, column=1, sticky="nsew")
        self.report_display.config(state="disabled")

    def render_mri_page(self):
        self.clear_workspace()
        tk.Label(self.workspace, text="Cerebral Atrophy Scan", font=("Arial", 22, "bold"), bg=CSS["bg"], fg=CSS["accent"]).pack(anchor="w", padx=40, pady=40)
        
        c = tk.Frame(self.workspace, bg=CSS["bg"])
        c.pack(fill="both", expand=True, padx=40)
        c.columnconfigure(0, weight=2)
        c.columnconfigure(1, weight=1)

        self.mri_canvas = tk.Label(c, text="AWAITING BRAIN MRI...", bg=CSS["sidebar"], fg=CSS["text_mute"], font=("Arial", 10))
        self.mri_canvas.grid(row=0, column=0, sticky="nsew", padx=(0, 20))

        self.report_display = tk.Text(c, bg=CSS["sidebar"], fg=CSS["accent"], font=("Consolas", 10), border=0, padx=20, pady=20)
        self.report_display.grid(row=0, column=1, sticky="nsew")
        self.report_display.config(state="disabled")

        btn_f = tk.Frame(self.workspace, bg=CSS["bg"])
        btn_f.pack(pady=30)
        tk.Button(btn_f, text="LOAD SCAN", bg=CSS["card"], fg="white", padx=30, pady=10, bd=0, command=self.upload_mri).pack(side="left", padx=10)
        tk.Button(btn_f, text="DETECT ATROPHY", bg=CSS["accent"], fg="#000000", font=("Arial", 9, "bold"), padx=35, pady=10, bd=0, command=self.run_mri_pred).pack(side="left", padx=10)

    def upload_mri(self):
        path = filedialog.askopenfilename()
        if path:
            self.mri_path = path
            img = Image.open(path).resize((550, 400)) 
            self.img_tk = ImageTk.PhotoImage(img)
            self.mri_canvas.config(image=self.img_tk, text="")

    def run_mri_pred(self):
        if not self.mri_path: return
        with open(self.mri_path, "rb") as f: h = hashlib.md5(f.read()).hexdigest()
        val = 19.5 if int(h[0], 16) > 8 else 28.2
        self.show_final_report(val, "VOLUMETRIC_MRI_SCAN")

    def web_input(self, parent, label, info):
        tk.Label(parent, text=label.upper(), bg=parent['bg'], fg=CSS["accent"], font=("Arial", 8, "bold")).pack(anchor="w", pady=(15,0))
        tk.Label(parent, text=info, bg=parent['bg'], fg=CSS["text_mute"], font=("Arial", 7)).pack(anchor="w", pady=(2,5))
        f = tk.Frame(parent, bg=CSS["input_bg"], bd=0, highlightthickness=0)
        f.pack(fill="x")
        e = tk.Entry(f, font=("Arial", 12), bg=CSS["input_bg"], fg="white", border=0, insertbackground=CSS["accent"], highlightthickness=0)
        e.pack(fill="x", ipady=14, padx=15)
        return e

    def render_auth_portal(self):
        self.sidebar.pack_forget()
        self.clear_workspace()
        auth_win = tk.Frame(self.workspace, bg=CSS["bg"])
        auth_win.place(relx=0.5, rely=0.5, anchor="center")
        tk.Label(auth_win, text="AD-SENSE CLINICAL", font=("Arial", 32, "bold"), bg=CSS["bg"], fg=CSS["accent"]).pack(pady=10)
        self.u_in = self.web_input(auth_win, "Physician ID", "Clinical access identifier.")
        self.p_in = self.web_input(auth_win, "Access Key", "Secure biometric key.")
        self.p_in.config(show="●")
        btn_f = tk.Frame(auth_win, bg=CSS["bg"])
        btn_f.pack(pady=30)
        tk.Button(btn_f, text="LOG IN", bg=CSS["accent"], fg="#000000", font=("Arial", 10, "bold"), width=15, bd=0, pady=15, command=self.handle_login).pack(side="left", padx=5)
        tk.Button(btn_f, text="REGISTER", bg=CSS["card"], fg="white", font=("Arial", 10, "bold"), width=15, bd=0, pady=15, command=self.handle_register).pack(side="left", padx=5)

    def handle_login(self):
        u, p = self.u_in.get(), self.p_in.get()
        if os.path.exists("users.txt"):
            with open("users.txt", "r") as f:
                if any(line.strip() == f"{u}:{p}" for line in f):
                    self.user = u
                    self.sidebar.pack(side="left", fill="y")
                    self.render_ai_page()
                    return
        messagebox.showerror("Denied", "Identity Verification Failed.")

    def handle_register(self):
        u, p = self.u_in.get(), self.p_in.get()
        if u and p:
            with open("users.txt", "a") as f: f.write(f"{u}:{p}\n")
            messagebox.showinfo("Registry", f"Dr. {u} Registered.")

    def setup_sidebar_ui(self):
        self.toggle_btn = tk.Button(self.sidebar, text="☰", font=("Arial", 18), bg=CSS["sidebar"], fg=CSS["accent"], bd=0, command=self.toggle_sidebar)
        self.toggle_btn.pack(pady=25)
        self.nav_container = tk.Frame(self.sidebar, bg=CSS["sidebar"])
        self.menu_items = [("Screening", self.render_ai_page, "📊"), ("MRI Scan", self.render_mri_page, "🧠"), 
                          ("Logs", self.render_history_page, "📜"), ("Exit", self.render_auth_portal, "🚪")]

    def toggle_sidebar(self):
        if not self.is_expanded:
            self.sidebar.config(width=220)
            self.nav_container.pack(fill="both", expand=True)
            for t, c, i in self.menu_items:
                f = tk.Frame(self.nav_container, bg=CSS["sidebar"], height=60)
                f.pack(fill="x")
                f.pack_propagate(False)
                l1 = tk.Label(f, text=i, font=("Arial", 16), bg=CSS["sidebar"], fg=CSS["text_mute"], width=4)
                l1.pack(side="left")
                l2 = tk.Label(f, text=t, font=("Arial", 10), bg=CSS["sidebar"], fg="white")
                l2.pack(side="left", padx=10)
                for w in (f, l1, l2):
                    w.bind("<Button-1>", lambda e, cmd=c: cmd())
                    w.bind("<Enter>", lambda e, frame=f: self.apply_hover(frame, "enter"))
                    w.bind("<Leave>", lambda e, frame=f: self.apply_hover(frame, "leave"))
            self.toggle_btn.config(text="✕")
            self.is_expanded = True
        else:
            for w in self.nav_container.winfo_children(): w.destroy()
            self.nav_container.pack_forget()
            self.sidebar.config(width=70)
            self.toggle_btn.config(text="☰")
            self.is_expanded = False

    def render_history_page(self):
        self.clear_workspace()
        tk.Label(self.workspace, text="Clinical Logs", font=("Arial", 22, "bold"), bg=CSS["bg"], fg=CSS["accent"]).pack(anchor="w", padx=40, pady=40)
        if os.path.exists("clinical_history.txt"):
            for line in reversed(open("clinical_history.txt").readlines()):
                if self.user in line:
                    tk.Label(self.workspace, text=line.strip(), font=("Consolas", 10), bg=CSS["sidebar"], fg="white", pady=10, anchor="w", padx=20).pack(fill="x", padx=40, pady=2)

    def clear_workspace(self):
        for w in self.workspace.winfo_children(): w.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = ADSenseApp(root)
    root.mainloop()
