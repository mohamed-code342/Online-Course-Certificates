import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from web3 import Web3
import json, os, threading, math

# ── Connect ───────────────────────────────────────────────────────────
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:8545"))

addresses_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "addresses.json")
with open(addresses_path, "r", encoding="utf-8") as f:
    addresses = json.load(f)

registry_address = w3.to_checksum_address(addresses["registry_address"])
coin_address     = w3.to_checksum_address(addresses["coin_address"])
ADMIN_PASSWORD   = "admin123"

REGISTRY_ABI = json.loads('[{"inputs":[],"stateMutability":"nonpayable","type":"constructor"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"},{"indexed":true,"internalType":"address","name":"student","type":"address"},{"indexed":false,"internalType":"string","name":"courseName","type":"string"},{"indexed":false,"internalType":"uint256","name":"issueDate","type":"uint256"}],"name":"CertificateIssued","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"}],"name":"CertificateRevoked","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"uint256","name":"certId","type":"uint256"}],"name":"CertificateUpdated","type":"event"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"oldAdmin","type":"address"},{"indexed":true,"internalType":"address","name":"newAdmin","type":"address"}],"name":"OwnershipTransferred","type":"event"},{"inputs":[],"name":"admin","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string[]","name":"studentNames","type":"string[]"},{"internalType":"string[]","name":"courseNames","type":"string[]"},{"internalType":"address[]","name":"studentAddresses","type":"address[]"}],"name":"batchIssueCertificates","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"","type":"uint256"}],"name":"certificates","outputs":[{"internalType":"uint256","name":"id","type":"uint256"},{"internalType":"string","name":"studentName","type":"string"},{"internalType":"string","name":"courseName","type":"string"},{"internalType":"address","name":"studentAddress","type":"address"},{"internalType":"uint256","name":"issueDate","type":"uint256"},{"internalType":"bool","name":"isValid","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string","name":"courseName","type":"string"}],"name":"countCertificatesByCourse","outputs":[{"internalType":"uint256","name":"count","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[],"name":"getAdmin","outputs":[{"internalType":"address","name":"","type":"address"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"user","type":"address"}],"name":"isRegistered","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string","name":"studentName","type":"string"},{"internalType":"string","name":"courseName","type":"string"},{"internalType":"address","name":"studentAddress","type":"address"}],"name":"issueCertificate","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"pause","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"paused","outputs":[{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"string","name":"name","type":"string"}],"name":"registerUser","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"certId","type":"uint256"}],"name":"revokeCertificate","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"resume","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"totalCertificates","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"newAdmin","type":"address"}],"name":"transferOwnership","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"uint256","name":"certId","type":"uint256"},{"internalType":"string","name":"newStudentName","type":"string"},{"internalType":"string","name":"newCourseName","type":"string"}],"name":"updateCertificate","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[{"internalType":"address","name":"","type":"address"}],"name":"userNames","outputs":[{"internalType":"string","name":"","type":"string"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"uint256","name":"certId","type":"uint256"}],"name":"verifyCertificate","outputs":[{"internalType":"string","name":"","type":"string"},{"internalType":"string","name":"","type":"string"},{"internalType":"address","name":"","type":"address"},{"internalType":"uint256","name":"issueDate","type":"uint256"},{"internalType":"bool","name":"","type":"bool"}],"stateMutability":"view","type":"function"}]')

COIN_ABI = json.loads('[{"inputs":[],"stateMutability":"nonpayable","type":"constructor"},{"anonymous":false,"inputs":[{"indexed":true,"internalType":"address","name":"from","type":"address"},{"indexed":true,"internalType":"address","name":"to","type":"address"},{"indexed":false,"internalType":"uint256","name":"value","type":"uint256"}],"name":"Transfer","type":"event"},{"inputs":[{"internalType":"address","name":"","type":"address"}],"name":"balanceOf","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"},{"inputs":[{"internalType":"address","name":"to","type":"address"},{"internalType":"uint256","name":"amount","type":"uint256"}],"name":"mint","outputs":[],"stateMutability":"nonpayable","type":"function"},{"inputs":[],"name":"totalSupply","outputs":[{"internalType":"uint256","name":"","type":"uint256"}],"stateMutability":"view","type":"function"}]')

registry      = w3.eth.contract(address=registry_address, abi=REGISTRY_ABI)
coin          = w3.eth.contract(address=coin_address,     abi=COIN_ABI)
ADMIN_ACCOUNT = w3.eth.accounts[0]

# ── Design Tokens ─────────────────────────────────────────────────────
BG       = "#080b14"
BG2      = "#0d1120"
PANEL    = "#111527"
CARD     = "#161b2e"
CARD2    = "#1c2240"
BORDER   = "#2a3156"
BORDER2  = "#3d4a7a"

ACCENT   = "#6c63ff"       # Electric violet
ACCENT2  = "#00e5ff"       # Cyan holographic
ACCENT3  = "#ff6584"       # Coral
GOLD     = "#ffd700"

TEXT     = "#e2e8f8"
TEXT2    = "#8892b0"
TEXT3    = "#4a5578"

SUCCESS  = "#00d68f"
DANGER   = "#ff4d6d"
WARNING  = "#ffb703"

FONT_MONO = "Consolas"
FONT_UI   = "Segoe UI"

# ── Styles ────────────────────────────────────────────────────────────
def configure_styles():
    style = ttk.Style()
    style.theme_use("clam")

    style.configure("Custom.TCombobox",
        fieldbackground=CARD2,
        background=CARD2,
        foreground=TEXT,
        arrowcolor=ACCENT2,
        bordercolor=BORDER2,
        lightcolor=BORDER,
        darkcolor=BORDER,
        selectbackground=ACCENT,
        selectforeground="#fff",
        padding=6,
        font=(FONT_MONO, 10),
    )
    style.map("Custom.TCombobox",
        fieldbackground=[("readonly", CARD2)],
        foreground=[("readonly", TEXT)],
        background=[("active", CARD2)],
        bordercolor=[("focus", ACCENT2)],
    )

    style.configure("Vertical.TScrollbar",
        background=CARD2,
        troughcolor=CARD,
        bordercolor=BORDER,
        arrowcolor=TEXT2,
        relief="flat",
        width=10,
    )

def send_tx(fn, sender=None):
    sender = sender or ADMIN_ACCOUNT
    try:
        tx = fn.build_transaction({
            "from":     sender,
            "nonce":    w3.eth.get_transaction_count(sender),
            "gas":      500000,
            "gasPrice": w3.to_wei("2", "gwei"),
        })
        tx_hash = w3.eth.send_transaction(tx)
        return w3.eth.wait_for_transaction_receipt(tx_hash)
    except Exception as e:
        print(f"TX Error: {e}")
        return None

# ══════════════════════════════════════════════════════════════════════
class GlowCanvas(tk.Canvas):
    """Animated background canvas with floating orbs"""
    def __init__(self, parent, **kw):
        super().__init__(parent, bg=BG, highlightthickness=0, **kw)
        self._orbs = []
        self._tick = 0
        self._init_orbs()
        self._animate()

    def _init_orbs(self):
        configs = [
            (120, 80,  80, ACCENT,  0.4),
            (680, 200, 60, ACCENT2, 0.3),
            (400, 500, 90, "#3a1d8a", 0.5),
            (800, 400, 50, ACCENT2, 0.25),
            (200, 400, 40, ACCENT3, 0.2),
        ]
        for x, y, r, color, speed in configs:
            self._orbs.append({"x": x, "y": y, "r": r, "color": color,
                                "speed": speed, "phase": len(self._orbs) * 1.2})

    def _hex_to_rgb(self, hex_color):
        h = hex_color.lstrip("#")
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

    def _blend(self, fg_hex, bg_hex, alpha):
        fg = self._hex_to_rgb(fg_hex)
        bg = self._hex_to_rgb(bg_hex)
        r = int(fg[0]*alpha + bg[0]*(1-alpha))
        g = int(fg[1]*alpha + bg[1]*(1-alpha))
        b = int(fg[2]*alpha + bg[2]*(1-alpha))
        return f"#{r:02x}{g:02x}{b:02x}"

    def _animate(self):
        self._tick += 0.015
        self.delete("orb")
        for orb in self._orbs:
            dy = math.sin(self._tick * orb["speed"] + orb["phase"]) * 18
            dx = math.cos(self._tick * orb["speed"] * 0.7 + orb["phase"]) * 10
            cx = orb["x"] + dx
            cy = orb["y"] + dy
            r  = orb["r"]
            # Draw layered glow
            for i, factor in enumerate([2.5, 1.8, 1.2, 0.6]):
                alpha = [0.04, 0.06, 0.10, 0.18][i]
                color = self._blend(orb["color"], BG, alpha)
                self.create_oval(cx - r*factor, cy - r*factor,
                                 cx + r*factor, cy + r*factor,
                                 fill=color, outline="", tags="orb")
        self.after(40, self._animate)


class Tooltip:
    def __init__(self, widget, text):
        self.widget = widget
        self.text   = text
        self.tip    = None
        widget.bind("<Enter>", self.show)
        widget.bind("<Leave>", self.hide)

    def show(self, e=None):
        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        self.tip = tk.Toplevel(self.widget)
        self.tip.wm_overrideredirect(True)
        self.tip.wm_geometry(f"+{x}+{y}")
        tk.Label(self.tip, text=self.text, font=(FONT_MONO, 9),
                 bg=CARD2, fg=ACCENT2, padx=10, pady=4,
                 relief="flat", bd=0).pack()

    def hide(self, e=None):
        if self.tip:
            self.tip.destroy()
            self.tip = None


class NavButton(tk.Canvas):
    """Custom animated nav button"""
    def __init__(self, parent, text, icon, command, **kw):
        super().__init__(parent, bg=PANEL, highlightthickness=0,
                         width=164, height=44, cursor="hand2", **kw)
        self.text    = text
        self.icon    = icon
        self.command = command
        self.active  = False
        self._hover  = False
        self._draw()
        self.bind("<Enter>",    self._on_enter)
        self.bind("<Leave>",    self._on_leave)
        self.bind("<Button-1>", self._on_click)

    def _draw(self):
        self.delete("all")
        if self.active:
            self.create_rectangle(0, 0, 4, 44, fill=ACCENT, outline="")
            self.create_rectangle(4, 0, 164, 44, fill=CARD2, outline="")
            txt_color  = TEXT
            icon_color = ACCENT2
        elif self._hover:
            self.create_rectangle(0, 0, 164, 44, fill=CARD, outline="")
            txt_color  = TEXT
            icon_color = ACCENT
        else:
            txt_color  = TEXT2
            icon_color = TEXT3

        self.create_text(22, 22, text=self.icon, font=("Segoe UI Emoji", 13),
                         fill=icon_color, anchor="w")
        self.create_text(44, 22, text=self.text, font=(FONT_UI, 10, "bold"),
                         fill=txt_color, anchor="w")

    def set_active(self, val):
        self.active = val
        self._draw()

    def _on_enter(self, e):
        self._hover = True
        self._draw()

    def _on_leave(self, e):
        self._hover = False
        self._draw()

    def _on_click(self, e):
        self.command()


class StyledEntry(tk.Frame):
    """Entry with label + glow border on focus"""
    def __init__(self, parent, label, placeholder="", password=False, **kw):
        super().__init__(parent, bg=CARD, **kw)
        self.label_text = label

        tk.Label(self, text=label, font=(FONT_MONO, 9),
                 bg=CARD, fg=TEXT2).pack(anchor="w", pady=(0, 3))

        container = tk.Frame(self, bg=BORDER, padx=1, pady=1)
        container.pack(fill="x")

        inner = tk.Frame(container, bg=CARD2)
        inner.pack(fill="x")

        show = "*" if password else ""
        self.entry = tk.Entry(inner, font=(FONT_MONO, 10), bg=CARD2, fg=TEXT,
                              insertbackground=ACCENT2, bd=0, show=show,
                              highlightthickness=0, relief="flat")
        self.entry.pack(fill="x", padx=10, pady=8)

        self._container = container
        self.entry.bind("<FocusIn>",  self._focus_in)
        self.entry.bind("<FocusOut>", self._focus_out)

        if placeholder:
            self.entry.insert(0, placeholder)
            self.entry.config(fg=TEXT3)
            self.entry.bind("<FocusIn>",  lambda e: (self._focus_in(e),  self._clear_ph(placeholder)))
            self.entry.bind("<FocusOut>", lambda e: (self._focus_out(e), self._set_ph(placeholder)))

    def _clear_ph(self, ph):
        if self.entry.get() == ph:
            self.entry.delete(0, "end")
            self.entry.config(fg=TEXT)

    def _set_ph(self, ph):
        if not self.entry.get():
            self.entry.insert(0, ph)
            self.entry.config(fg=TEXT3)

    def _focus_in(self, e=None):
        self._container.config(bg=ACCENT2)

    def _focus_out(self, e=None):
        self._container.config(bg=BORDER)

    def get(self):
        return self.entry.get()

    def delete(self, a, b):
        self.entry.delete(a, b)


class GlowButton(tk.Canvas):
    """Holographic glow button"""
    def __init__(self, parent, text, command, style="primary", width=140, **kw):
        h = 38
        super().__init__(parent, bg=CARD, highlightthickness=0,
                         width=width, height=h, cursor="hand2", **kw)
        self.text    = text
        self.command = command
        self.style   = style
        self.width   = width
        self.height  = h
        self._hover  = False
        self._draw()
        self.bind("<Enter>",    self._on_enter)
        self.bind("<Leave>",    self._on_leave)
        self.bind("<Button-1>", lambda e: command())

    def _draw(self):
        self.delete("all")
        w, h = self.width, self.height
        colors = {
            "primary": (ACCENT,  "#8b85ff" if self._hover else ACCENT),
            "success": (SUCCESS, "#00ffaa" if self._hover else SUCCESS),
            "danger":  (DANGER,  "#ff6b8a" if self._hover else DANGER),
            "cyan":    (ACCENT2, "#40eeff" if self._hover else ACCENT2),
        }
        base, glow = colors.get(self.style, colors["primary"])

        if self._hover:
            self.create_rectangle(0, 0, w, h, fill=glow, outline="")
            self.create_rectangle(2, 2, w-2, h-2, fill=CARD2, outline="")
            self.create_rectangle(3, 3, w-3, h-3, fill=CARD2, outline="")
        else:
            self.create_rectangle(0, 0, w, h, outline=base, fill=CARD2, width=1)

        txt_color = glow if self._hover else base
        self.create_text(w//2, h//2, text=self.text,
                         font=(FONT_UI, 10, "bold"), fill=txt_color)

    def _on_enter(self, e):
        self._hover = True
        self._draw()

    def _on_leave(self, e):
        self._hover = False
        self._draw()


class ResultCard(tk.Frame):
    """Styled result display card"""
    def __init__(self, parent, status="info", **kw):
        colors = {
            "success": (SUCCESS, "#002a1d"),
            "error":   (DANGER,  "#2a0010"),
            "info":    (ACCENT2, "#001a24"),
        }
        fg, bg = colors.get(status, colors["info"])
        super().__init__(parent, bg=bg, padx=16, pady=12,
                         highlightbackground=fg, highlightthickness=1, **kw)
        self._fg = fg

    def add_row(self, label, value):
        row = tk.Frame(self, bg=self["bg"])
        row.pack(fill="x", pady=2)
        tk.Label(row, text=label, font=(FONT_MONO, 9), bg=self["bg"],
                 fg=self._fg, width=12, anchor="w").pack(side="left")
        tk.Label(row, text=value, font=(FONT_MONO, 9, "bold"), bg=self["bg"],
                 fg=TEXT, anchor="w", wraplength=380, justify="left").pack(side="left", padx=6)

    def add_text(self, text):
        tk.Label(self, text=text, font=(FONT_MONO, 10), bg=self["bg"],
                 fg=self._fg, justify="left").pack(anchor="w")


class SmartDropdown(tk.Frame):
    """
    Dropdown with a '✏ Enter manually' option.
    When that option is chosen, a text entry appears below.
    """
    def __init__(self, parent, label, options_map, **kw):
        """
        options_map: dict of {display_label: address}
        """
        super().__init__(parent, bg=CARD, **kw)
        self._options_map = options_map  # label -> address
        self._manual_mode = False

        tk.Label(self, text=label, font=(FONT_MONO, 9),
                 bg=CARD, fg=TEXT2).pack(anchor="w", pady=(0, 3))

        # ── Dropdown ──────────────────────────────────────────────────
        dd_frame = tk.Frame(self, bg=BORDER, padx=1, pady=1)
        dd_frame.pack(fill="x")
        dd_inner = tk.Frame(dd_frame, bg=CARD2)
        dd_inner.pack(fill="x")

        MANUAL_LABEL     = ">> Enter address manually <<"
        PLACEHOLDER      = "-- Select or type an address --"
        all_labels       = [PLACEHOLDER, MANUAL_LABEL] + list(options_map.keys())

        self._var = tk.StringVar(value=PLACEHOLDER)
        self._PLACEHOLDER = PLACEHOLDER
        self._combo = ttk.Combobox(dd_inner, textvariable=self._var,
                                    state="readonly", values=all_labels,
                                    font=(FONT_MONO, 10), style="Custom.TCombobox")
        self._combo.pack(fill="x", padx=6, pady=4)
        self._combo.bind("<<ComboboxSelected>>", self._on_select)

        # ── Manual entry (hidden by default) ─────────────────────────
        self._manual_frame = tk.Frame(self, bg=CARD)
        self._manual_lbl = tk.Label(self._manual_frame,
                                    
                                     font=(FONT_MONO, 9), bg=CARD, fg=ACCENT2)
        self._manual_lbl.pack(anchor="w", pady=(6, 2))

        mentry_border = tk.Frame(self._manual_frame, bg=ACCENT2, padx=1, pady=1)
        mentry_border.pack(fill="x")
        mentry_inner = tk.Frame(mentry_border, bg=CARD2)
        mentry_inner.pack(fill="x")
        self._manual_entry = tk.Entry(mentry_inner, font=(FONT_MONO, 10),
                                       bg=CARD2, fg=TEXT, insertbackground=ACCENT2,
                                       bd=0, highlightthickness=0)
        self._manual_entry.pack(fill="x", padx=10, pady=8)
        self._manual_entry.insert(0, "0x...")
        self._manual_entry.bind("<FocusIn>",  self._clear_ph)
        self._manual_entry.bind("<FocusOut>", self._set_ph)

        self._MANUAL_LABEL = MANUAL_LABEL

    def _on_select(self, e=None):
        if self._var.get() == self._MANUAL_LABEL:
            self._manual_frame.pack(fill="x", pady=(4, 0))
            self._manual_mode = True
        else:
            self._manual_frame.pack_forget()
            self._manual_mode = False

    def _clear_ph(self, e=None):
        if self._manual_entry.get() == "0x...":
            self._manual_entry.delete(0, "end")
            self._manual_entry.config(fg=TEXT)

    def _set_ph(self, e=None):
        if not self._manual_entry.get():
            self._manual_entry.insert(0, "0x...")
            self._manual_entry.config(fg=TEXT3)

    def get_address(self):
        """Returns the selected/typed address, or raises ValueError if invalid."""
        if self._manual_mode:
            raw = self._manual_entry.get().strip()
            if raw == "0x..." or not raw:
                raise ValueError("Please enter a wallet address.")
            return w3.to_checksum_address(raw)
        else:
            label = self._var.get()
            if label == self._MANUAL_LABEL:
                raise ValueError("Please select an address or enter one manually.")
            return self._options_map[label]


# ══════════════════════════════════════════════════════════════════════
class CertApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("CertChain — Certificate Registry")
        self.geometry("980x680")
        self.configure(bg=BG)
        self.resizable(False, False)
        self.is_admin  = False
        self._nav_btns = {}
        configure_styles()
        self._build()

    # ── Layout ────────────────────────────────────────────────────────
    def _build(self):
        # Background canvas
        self._bg_canvas = GlowCanvas(self, width=980, height=680)
        self._bg_canvas.place(x=0, y=0)

        # Root frame
        root = tk.Frame(self, bg=BG, bd=0)
        root.place(x=0, y=0, width=980, height=680)

        # Header
        hdr = tk.Frame(root, bg=PANEL, height=62)
        hdr.pack(fill="x")
        hdr.pack_propagate(False)

        tk.Frame(hdr, bg=BORDER2, height=1).pack(side="bottom", fill="x")

        logo_frame = tk.Frame(hdr, bg=PANEL)
        logo_frame.pack(side="left", padx=20)
        tk.Label(logo_frame, text="⬡", font=("Segoe UI Emoji", 22), bg=PANEL, fg=ACCENT).pack(side="left")
        tk.Label(logo_frame, text=" CertChain", font=(FONT_UI, 15, "bold"), bg=PANEL, fg=TEXT).pack(side="left")
        tk.Label(logo_frame, text="  v1.0", font=(FONT_MONO, 9), bg=PANEL, fg=TEXT3).pack(side="left", pady=(6, 0))

        right_hdr = tk.Frame(hdr, bg=PANEL)
        right_hdr.pack(side="right", padx=20)

        self.conn_dot = tk.Label(right_hdr, text="●", font=(FONT_UI, 11), bg=PANEL, fg=SUCCESS)
        self.conn_dot.pack(side="left")
        self.conn_lbl = tk.Label(right_hdr, text=" Ganache", font=(FONT_MONO, 9), bg=PANEL, fg=TEXT2)
        self.conn_lbl.pack(side="left")

        self.admin_badge = tk.Label(right_hdr, text="", font=(FONT_MONO, 9, "bold"), bg=PANEL, fg=GOLD)
        self.admin_badge.pack(side="left", padx=(20, 0))

        self._check_conn()

        # Body
        body = tk.Frame(root, bg=BG)
        body.pack(fill="both", expand=True)

        # Sidebar
        self.sidebar = tk.Frame(body, bg=PANEL, width=190)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Frame(self.sidebar, bg=BORDER, width=1).pack(side="right", fill="y")

        tk.Label(self.sidebar, text="N A V I G A T I O N", font=(FONT_MONO, 8),
                 bg=PANEL, fg=TEXT3).pack(pady=(20, 8), padx=18, anchor="w")

        # Initial Sidebar Build
        self.rebuild_sidebar()

        # Main Content
        self.content = tk.Frame(body, bg=BG)
        self.content.pack(side="left", fill="both", expand=True, padx=28, pady=24)

        self._nav(self.show_verify, "Verify Cert")

    def rebuild_sidebar(self):
            """Rebuild sidebar dynamically after login/logout"""
            # Clear old content
            for widget in self.sidebar.winfo_children():
                if widget != self.sidebar:  # avoid destroying the frame itself
                    widget.destroy()

            self._nav_btns.clear()

            # Common buttons
            common_nav = [
                ("Verify Cert",   "🔍", self.show_verify),
                ("Check Balance", "💰", self.show_balance),
            ]
            for label, icon, cmd in common_nav:
                btn = NavButton(self.sidebar, label, icon, lambda c=cmd, l=label: self._nav(c, l))
                btn.pack(fill="x", padx=8, pady=2)
                self._nav_btns[label] = btn

            # Admin Only
            if self.is_admin:
                admin_nav = [
                    ("Issue Cert",    "📜", self.show_issue),
                    ("Transfer Admin", "🔄", self.show_transfer),
                    ("Pause / Resume","⏯️", self.show_pause),
                    ("Dashboard",     "📊", self.show_dashboard),
                ]
                for label, icon, cmd in admin_nav:
                    btn = NavButton(self.sidebar, label, icon, lambda c=cmd, l=label: self._nav(c, l))
                    btn.pack(fill="x", padx=8, pady=2)
                    self._nav_btns[label] = btn
            else:
                dashboard_btn = NavButton(self.sidebar, "Dashboard", "📊", 
                                        lambda: self._nav(self.show_dashboard, "Dashboard"))
                dashboard_btn.pack(fill="x", padx=8, pady=2)
                self._nav_btns["Dashboard"] = dashboard_btn

            # Separator + Login Button
            tk.Frame(self.sidebar, bg=BORDER, height=1).pack(fill="x", padx=16, pady=14)

            btn_text = "Logout Admin" if self.is_admin else "Admin Login"
            self._login_btn = NavButton(self.sidebar, btn_text, "🔐", self.show_login)
            self._login_btn.pack(fill="x", padx=8, pady=2)

    def _nav(self, cmd, label):
        for l, btn in self._nav_btns.items():
            btn.set_active(l == label)
        cmd()

    def _check_conn(self):
        if w3.is_connected():
            self.conn_dot.config(fg=SUCCESS)
            self.conn_lbl.config(text=" Connected · Ganache")
        else:
            self.conn_dot.config(fg=DANGER)
            self.conn_lbl.config(text=" Disconnected")

    def _clear(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def _page_header(self, title, subtitle=""):
        self._clear()
        hdr = tk.Frame(self.content, bg=BG)
        hdr.pack(fill="x", pady=(0, 20))

        tk.Label(hdr, text=title, font=(FONT_UI, 16, "bold"),
                 bg=BG, fg=TEXT).pack(anchor="w")
        if subtitle:
            tk.Label(hdr, text=subtitle, font=(FONT_MONO, 9),
                     bg=BG, fg=TEXT2).pack(anchor="w", pady=(2, 0))

        # Divider
        div = tk.Canvas(hdr, bg=BG, highlightthickness=0, height=2, width=700)
        div.pack(anchor="w", pady=(8, 0))
        div.create_line(0, 1, 300, 1, fill=BORDER2, width=1)
        div.create_line(0, 1, 80, 1, fill=ACCENT, width=2)

    def _card_frame(self):
        f = tk.Frame(self.content, bg=CARD, padx=24, pady=20,
                     highlightbackground=BORDER2, highlightthickness=1)
        f.pack(fill="x")
        return f

    def _get_accounts_map(self):
        accounts = w3.eth.accounts
        options  = {}
        for acc in accounts:
            try:
                name = registry.functions.userNames(acc).call()
            except:
                name = ""
            label = f"{acc}"
            options[label] = acc
        return options

    # ── Verify ────────────────────────────────────────────────────────
    def show_verify(self):
        self._page_header("Verify Certificate", "Check the validity of any certificate by ID")
        f = self._card_frame()

        self.v_id = StyledEntry(f, "CERTIFICATE ID", placeholder="e.g. 1")
        self.v_id.pack(fill="x", pady=(0, 14))

        btn_row = tk.Frame(f, bg=CARD)
        btn_row.pack(anchor="w")
        GlowButton(btn_row, "  🔍  Verify", self._do_verify,
                   style="cyan", width=150).pack(side="left")

        self.v_out = tk.Frame(self.content, bg=BG)
        self.v_out.pack(fill="x", pady=(14, 0))

    def _do_verify(self):
        for w in self.v_out.winfo_children(): w.destroy()
        try:
            cid = int(self.v_id.get())
            r   = registry.functions.verifyCertificate(cid).call()
            valid = r[4]
            card  = ResultCard(self.v_out, status="success" if valid else "error")
            card.pack(fill="x")
            card.add_row("Student",  r[0])
            card.add_row("Course",   r[1])
            card.add_row("Address",  r[2])
            card.add_row("Status",   "✅  Valid Certificate" if valid else "❌  Revoked")
        except Exception as e:
            card = ResultCard(self.v_out, status="error")
            card.pack(fill="x")
            card.add_text(f"Certificate not found or error:\n{e}")

    # ── Balance ───────────────────────────────────────────────────────
    def show_balance(self):
        self._page_header("Check Balance", "View ETH and CERT token balances")
        f = self._card_frame()

        self.b_dropdown = SmartDropdown(f, "SELECT ACCOUNT", self._get_accounts_map())
        self.b_dropdown.pack(fill="x", pady=(0, 14))

        GlowButton(f, "  💰  Check", self._do_balance,
                   style="cyan", width=150).pack(anchor="w")

        self.b_out = tk.Frame(self.content, bg=BG)
        self.b_out.pack(fill="x", pady=(14, 0))

    def _do_balance(self):
        for w in self.b_out.winfo_children(): w.destroy()
        try:
            addr = self.b_dropdown.get_address()
            cert = coin.functions.balanceOf(addr).call()
            eth  = w3.from_wei(w3.eth.get_balance(addr), "ether")

            card = ResultCard(self.b_out, status="info")
            card.pack(fill="x")
            card.add_row("Address",  addr)
            card.add_row("CERT",     f"{cert:,} CERT")
            card.add_row("ETH",      f"{eth:.4f} ETH")
        except Exception as e:
            card = ResultCard(self.b_out, status="error")
            card.pack(fill="x")
            card.add_text(f"Error: {e}")

    # ── Issue ─────────────────────────────────────────────────────────
    def show_issue(self):
        self._page_header("Issue Certificate", "🔐  Admin access required")
        f = self._card_frame()

        row1 = tk.Frame(f, bg=CARD)
        row1.pack(fill="x", pady=(0, 10))
        self.i_name = StyledEntry(row1, "STUDENT NAME", placeholder="Full name")
        self.i_name.pack(side="left", fill="x", expand=True, padx=(0, 12))
        self.i_course = StyledEntry(row1, "COURSE NAME", placeholder="e.g. Blockchain 101")
        self.i_course.pack(side="left", fill="x", expand=True)

        self.i_dropdown = SmartDropdown(f, "STUDENT ADDRESS", self._get_accounts_map())
        self.i_dropdown.pack(fill="x", pady=(0, 14))

        GlowButton(f, "  📜  Issue Certificate", self._do_issue,
                   style="primary", width=200).pack(anchor="w")

        self.i_out = tk.Frame(self.content, bg=BG)
        self.i_out.pack(fill="x", pady=(14, 0))

    def _do_issue(self):
        for w in self.i_out.winfo_children(): w.destroy()
        if not self.is_admin:
            card = ResultCard(self.i_out, status="error")
            card.pack(fill="x")
            card.add_text("Access denied. Please login as Admin first.")
            return
        try:
            addr    = self.i_dropdown.get_address()
            receipt = send_tx(registry.functions.issueCertificate(
                self.i_name.get(), self.i_course.get(), addr))
            ok = receipt and receipt.status == 1
            card = ResultCard(self.i_out, status="success" if ok else "error")
            card.pack(fill="x")
            card.add_text("✅  Certificate issued successfully!" if ok else "❌  Transaction failed.")
        except Exception as e:
            card = ResultCard(self.i_out, status="error")
            card.pack(fill="x")
            card.add_text(f"Error: {e}")

        # ── Transfer Admin ──────────────────────────────────────
    def show_transfer(self):
        self._page_header("Transfer Ownership", "Transfer admin rights to another wallet")

        f = self._card_frame()

        self.t_dropdown = SmartDropdown(
            f,
            "NEW ADMIN ADDRESS",
            self._get_accounts_map()
        )
        self.t_dropdown.pack(fill="x", pady=(0, 14))

        GlowButton(
            f,
            "  🔄  Transfer Ownership",
            self._do_transfer,
            style="danger",
            width=220
        ).pack(anchor="w")

        self.t_out = tk.Frame(self.content, bg=BG)
        self.t_out.pack(fill="x", pady=(14, 0))


    def _do_transfer(self):
        for w in self.t_out.winfo_children():
            w.destroy()

        if not self.is_admin:
            card = ResultCard(self.t_out, status="error")
            card.pack(fill="x")
            card.add_text("Access denied. Please login as Admin first.")
            return

        try:
            new_admin = self.t_dropdown.get_address()

            current_admin = registry.functions.getAdmin().call()

            receipt = send_tx(
                registry.functions.transferOwnership(new_admin),
                sender=current_admin
            )

            ok = receipt and receipt.status == 1

            card = ResultCard(
                self.t_out,
                status="success" if ok else "error"
            )
            card.pack(fill="x")

            if ok:
                card.add_text(
                    f"✅ Ownership transferred successfully!\n\nNew Admin:\n{new_admin}"
                )
            else:
                card.add_text("❌ Transfer failed.")

        except Exception as e:
            card = ResultCard(self.t_out, status="error")
            card.pack(fill="x")
            card.add_text(f"Error: {e}")
        
    # ── Pause / Resume ─────────────────────────────────────────────────
    def show_pause(self):
        # ── Security Check: Only Admin can access this page ──
        if not self.is_admin:
            self._page_header("Access Denied", "This section is for Admin only")
            f = self._card_frame()
            card = ResultCard(f, status="error")
            card.pack(fill="x")
            card.add_text("❌ You don't have permission to access this section.\nOnly the Admin can Pause or Resume the contract.")
            return

        # ── Admin Page Content ──
        self._page_header("Pause / Resume Contract", "Emergency Stop Control - Admin Only")
        f = self._card_frame()

        paused = registry.functions.paused().call()

        status_frame = tk.Frame(f, bg=CARD)
        status_frame.pack(fill="x", pady=(0, 20))

        tk.Label(status_frame, text="Current Status", font=(FONT_MONO, 10),
                 bg=CARD, fg=TEXT2).pack(anchor="w")
        
        status_text = "🛑 CONTRACT IS PAUSED" if paused else "✅ CONTRACT IS ACTIVE"
        status_color = DANGER if paused else SUCCESS
        tk.Label(status_frame, text=status_text, font=(FONT_UI, 14, "bold"),
                 bg=CARD, fg=status_color).pack(anchor="w", pady=8)

        btn_text = "▶️  Resume Contract" if paused else "⏸️  Pause Contract"
        btn_style = "danger" if not paused else "success"

        GlowButton(f, btn_text, self._toggle_pause, 
                   style=btn_style, width=220).pack(pady=10)

        self.pause_out = tk.Frame(self.content, bg=BG)
        self.pause_out.pack(fill="x", pady=20)

    def _toggle_pause(self):
        for w in self.pause_out.winfo_children(): 
            w.destroy()
        
        try:
            paused = registry.functions.paused().call()
            
            if not paused:
                # Pause the contract
                receipt = send_tx(registry.functions.pause())
                msg = "🛑 Contract has been PAUSED successfully!"
                color = DANGER
            else:
                # Resume the contract
                receipt = send_tx(registry.functions.resume())
                msg = "✅ Contract has been RESUMED successfully!"
                color = SUCCESS

            if receipt:
                card = ResultCard(self.pause_out, status="success" if not paused else "info")
                card.pack(fill="x")
                card.add_text(msg)
            else:
                card = ResultCard(self.pause_out, status="error")
                card.pack(fill="x")
                card.add_text("❌ Transaction failed!")
                
        except Exception as e:
            card = ResultCard(self.pause_out, status="error")
            card.pack(fill="x")
            card.add_text(f"Error: {e}")


    # ── Dashboard ─────────────────────────────────────────────────────
    def show_dashboard(self):
        self._page_header("Admin Dashboard", "Real-time blockchain statistics")

        stats_row = tk.Frame(self.content, bg=BG)
        stats_row.pack(fill="x", pady=(0, 16))

        self.dash_labels = {}
        stat_configs = [
            ("Total Certs",  "📜", ACCENT),
            ("CERT Minted",  "🪙", ACCENT2),
            ("Transactions", "⛓", SUCCESS),
        ]
        for i, (label, icon, color) in enumerate(stat_configs):
            card = tk.Frame(stats_row, bg=CARD, padx=18, pady=16,
                            highlightbackground=BORDER2, highlightthickness=1)
            card.grid(row=0, column=i, padx=(0, 10), sticky="nsew")
            stats_row.columnconfigure(i, weight=1)

            top = tk.Frame(card, bg=CARD)
            top.pack(fill="x")
            tk.Label(top, text=icon, font=("Segoe UI Emoji", 16),
                     bg=CARD, fg=color).pack(side="left")
            tk.Label(top, text=label, font=(FONT_MONO, 9),
                     bg=CARD, fg=TEXT2).pack(side="left", padx=6, pady=(4, 0))

            val = tk.Label(card, text="—", font=(FONT_UI, 28, "bold"),
                           bg=CARD, fg=color)
            val.pack(anchor="w", pady=(4, 0))
            self.dash_labels[label] = val

        GlowButton(self.content, "  ↻  Refresh", self._load_dashboard,
                   style="cyan", width=130).pack(anchor="w", pady=(0, 12))

        log_frame = tk.Frame(self.content, bg=CARD,
                              highlightbackground=BORDER2, highlightthickness=1)
        log_frame.pack(fill="x")

        tk.Label(log_frame, text="  ACTIVITY LOG", font=(FONT_MONO, 9),
                 bg=BORDER, fg=TEXT2, anchor="w"
                 ).pack(fill="x", pady=1)

        self.log = scrolledtext.ScrolledText(log_frame, height=8,
                                              font=(FONT_MONO, 9),
                                              bg=CARD, fg=TEXT2, bd=0,
                                              insertbackground=ACCENT,
                                              selectbackground=ACCENT)
        self.log.pack(fill="x", padx=2, pady=2)
        self._load_dashboard()

    def _load_dashboard(self):
        def run():
            try:
                total  = registry.functions.totalCertificates().call()
                supply = coin.functions.totalSupply().call()
                latest = w3.eth.block_number
                tx_count = 0
                for b in range(latest + 1):
                    block = w3.eth.get_block(b, full_transactions=True)
                    for tx in block.transactions:
                        if tx["to"] in [registry_address, coin_address]:
                            tx_count += 1
                self.dash_labels["Total Certs"].config(text=str(total))
                self.dash_labels["CERT Minted"].config(text=str(supply))
                self.dash_labels["Transactions"].config(text=str(tx_count))
                self.log.delete("1.0", "end")
                self.log.insert("end", f"[OK]  Blocks scanned   : {latest + 1}\n", "ok")
                self.log.insert("end", f"[OK]  Total certs      : {total}\n",      "ok")
                self.log.insert("end", f"[OK]  CERT supply      : {supply}\n",     "ok")
                self.log.insert("end", f"[OK]  Transactions     : {tx_count}\n",   "ok")
                self.log.insert("end", f"[OK]  Admin account    : {ADMIN_ACCOUNT}\n", "ok")
                self.log.tag_config("ok", foreground=SUCCESS)
            except Exception as e:
                self.log.insert("end", f"[ERR] {e}\n")
        threading.Thread(target=run, daemon=True).start()

    # ── Login ─────────────────────────────────────────────────────────
    def show_login(self):
        if self.is_admin:
            self.is_admin = False
            self.admin_badge.config(text="")
            self._login_btn.text = "Admin Login"
            self._login_btn._draw()
            messagebox.showinfo("Logged Out", "Admin session ended.")
            self._nav(self.show_verify, "Verify Cert")
            return

        self._page_header("Admin Login", "Authenticate to access privileged operations")
        f = self._card_frame()

        self.pw_entry = StyledEntry(f, "PASSWORD", password=True)
        self.pw_entry.pack(fill="x", pady=(0, 16))
        self.pw_entry.entry.focus()

        btn_row = tk.Frame(f, bg=CARD)
        btn_row.pack(anchor="w")
        GlowButton(btn_row, "  🔐  Login", self._do_login,
                   style="primary", width=140).pack(side="left")

        self.login_out = tk.Frame(self.content, bg=BG)
        self.login_out.pack(fill="x", pady=(14, 0))

        self.pw_entry.entry.bind("<Return>", lambda e: self._do_login())

    def _do_login(self):
        for w in self.login_out.winfo_children(): 
            w.destroy()
        
        if self.pw_entry.get() == ADMIN_PASSWORD:
            self.is_admin = True
            self.admin_badge.config(text="  ✦ Admin Mode")
            self._login_btn.text = "Logout Admin"
            self._login_btn._draw()
            card = ResultCard(self.login_out, status="success")
            card.pack(fill="x")
            card.add_text("✅ Login successful!\nRedirecting to Admin Dashboard...")
            
            self.after(1000, self._refresh_sidebar)
            
        else:
            card = ResultCard(self.login_out, status="error")
            card.pack(fill="x")
            card.add_text("❌ Incorrect password!")

    def _refresh_sidebar(self):
        """Refresh navigation after login/logout"""

        # Rebuild sidebar بالكامل
        self.rebuild_sidebar()

        # Clear current content
        for widget in self.content.winfo_children():
            widget.destroy()

        # Open correct page
        if self.is_admin:
            self._nav(self.show_dashboard, "Dashboard")
        else:
            self._nav(self.show_verify, "Verify Cert")  

# ══════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    if not w3.is_connected():
        print("ERROR: Cannot connect to Ganache!")
        exit()
    app = CertApp()
    app.mainloop()