import customtkinter as ctk

def build_dashboard(parent):
    card = ctk.CTkFrame(parent)
    card.grid(row=0,column =0,padx=15,pady=15)

    title = ctk.CTkFrame(card,text="Employees present")
    title.pack(pady=10)
    value = ctk.CTkLabel(card,text="18/20")
    value.pack(pady=10)