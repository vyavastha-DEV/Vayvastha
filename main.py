import customtkinter as ctk
from frontend.screens.dashboard import build_dashboard
def change_page(page):
    for frame in pages.values():
        frame.pack_forget()
    heading.configure(text=page)
    pages[page].pack(fill="both",expand=True)
app = ctk.CTk()
app.title("Vayvastha")
app.geometry("1200x750")

sidebar =  ctk.CTkFrame(app,width=220)
sidebar.pack(side="left",fill="y")

content=  ctk.CTkFrame(app)
content.pack(side="right", fill="both", expand=True)

heading = ctk.CTkLabel(content, text="Dashboard", font=("Arial", 28))
heading.pack(pady=30)
pages = {}
for page in ["Dashboard", "Employees","Materials","Productions"]:
    frame= ctk.CTkFrame(content)
    pages[page] = frame
    button = ctk.CTkButton(
        sidebar,
        text=page,
        command=lambda p=page:change_page(p)
    )
    button.pack(padx=20,pady=30)
build_dashboard(page["Dashboard"])
app.mainloop()