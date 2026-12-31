import customtkinter as ctk

NAVY, NAVY_2, TEAL, TEAL_H = "#12263F", "#0B1B30", "#176B66", "#1F857F"
BG, PANEL = ("#F1F5F9", "#0F172A"), ("#FFFFFF", "#1E293B")
FONT = "Segoe UI"

MENU = {
    "Overview": ["Dashboard"],
    "Human resources": ["Employees", "Attendance", "Leave", "Payroll"],
    "Factory operations": ["Inventory", "Suppliers & Purchases", "Production",
                           "Quality Control", "Sales & Dispatch", "Product Returns"],
    "Company management": ["Expenses", "Finance", "Assets", "Maintenance"],
}
ACTIONS = ["NFC / Attendance", "Inventory Stock", "Production Batches",
           "Sales & Dispatch", "Ask SATHI AI", "Reports Center"]


class Dashboard(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("VYAVASTHA - Mahashakti Energy Limited")
        self.geometry("1200x720")
        self.minsize(1000, 600)
        self.configure(fg_color=BG)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)
        self.nav_buttons = {}
        self.page = None

        self.build_sidebar()
        self.build_topbar()
        self.show_dashboard()

    def button(self, parent, text, command, **kw):
        opts = dict(fg_color=TEAL, hover_color=TEAL_H, font=(FONT, 12, "bold"), height=30)
        opts.update(kw)
        return ctk.CTkButton(parent, text=text, command=command, **opts)

    def build_sidebar(self):
        side = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color=NAVY)
        side.grid(row=0, column=0, rowspan=2, sticky="ns")
        side.grid_propagate(False)
        side.grid_rowconfigure(1, weight=1)
        side.grid_columnconfigure(0, weight=1)
        ctk.CTkLabel(side, text="VYAVASTHA", text_color="white",
                     font=(FONT, 18, "bold")).grid(row=0, column=0, sticky="w", padx=18, pady=14)
        scroll = ctk.CTkScrollableFrame(side, fg_color="transparent")
        scroll.grid(row=1, column=0, sticky="nsew")
        for section, items in MENU.items():
            ctk.CTkLabel(scroll, text=section, text_color="#7DD3C7",
                         font=(FONT, 11, "bold")).pack(anchor="w", padx=8, pady=(12, 2))
            for name in items:
                command = self.show_dashboard if name == "Dashboard" else (
                    lambda n=name: self.show_blank(n))
                b = self.button(scroll, name, command,
                                fg_color="transparent", anchor="w", font=(FONT, 12))
                b.pack(fill="x", padx=4, pady=1)
                self.nav_buttons[name] = b

    def build_topbar(self):
        bar = ctk.CTkFrame(self, height=50, corner_radius=0, fg_color=PANEL)
        bar.grid(row=0, column=1, sticky="ew")
        ctk.CTkLabel(bar, text="Mahashakti Energy Limited",
                     font=(FONT, 14, "bold")).pack(side="left", padx=16, pady=10)
        self.theme_btn = self.button(bar, "Dark", self.toggle_theme, width=60,
                                     fg_color=NAVY, hover_color=NAVY_2)
        self.theme_btn.pack(side="right", padx=14)
        self.button(bar, "Alerts", self.show_blank, width=80).pack(side="right")

    def show_blank(self, active=None):
        for name, b in self.nav_buttons.items():
            b.configure(fg_color=TEAL if name == active else "transparent")
        if self.page:
            self.page.destroy()
        self.page = ctk.CTkFrame(self, fg_color=BG, corner_radius=0)
        self.page.grid(row=1, column=1, sticky="nsew")

    def show_dashboard(self):
        self.show_blank("Dashboard")

        head = ctk.CTkFrame(self.page, fg_color="transparent")
        head.pack(fill="x", padx=18, pady=(14, 10))
        ctk.CTkLabel(head, text="Management Dashboard",
                     font=(FONT, 22, "bold")).pack(side="left")
        self.button(head, "Refresh", self.show_blank, width=90).pack(side="right")

        row = ctk.CTkFrame(self.page, fg_color="transparent")
        row.pack(fill="x", padx=14)
        for i, label in enumerate(ACTIONS):
            row.grid_columnconfigure(i, weight=1, uniform="actions")
            self.button(row, label, self.show_blank, width=100).grid(
                row=0, column=i, sticky="ew", padx=4)

    def toggle_theme(self):
        new = "light" if ctk.get_appearance_mode() == "Dark" else "dark"
        ctk.set_appearance_mode(new)
        self.theme_btn.configure(text="Light" if new == "dark" else "Dark")


if __name__ == "__main__":
    ctk.set_appearance_mode("light")
    Dashboard().mainloop()
