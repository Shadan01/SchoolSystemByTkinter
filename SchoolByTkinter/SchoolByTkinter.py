import tkinter
import customtkinter
from database import get_connection
connection = get_connection()
print("Database")
window = customtkinter.CTk()
window.title("School Management system")
window.geometry("1000x650")
window.configure(bg="#F5F5F5")
sidebar = customtkinter.CTkFrame(
    window,
    fg_color = "#241B35",
    width = 230,
    corner_radius = 20
    )
sidebar.pack(side = "left", fill = "y", padx = 7, pady = 7)
mainContent = customtkinter.CTkFrame(
    window,
    fg_color = "#F5F5F5"
    )
mainContent.pack(side = "right", fill = "both", expand = True)
def showDashboard():
    for widget in mainContent.winfo_children():
        widget.destroy()
    dashboardTitle = customtkinter.CTkLabel(
        mainContent, 
        text = "Dashboard",
        font = ("Segoe UI", 38, "bold"),
        text_color = "#404040"
        )
    dashboardTitle.pack(pady = 20)
    studentsCard = customtkinter.CTkFrame(
        mainContent,
        width = 250,
        height = 150,
        corner_radius = 15,
        fg_color = "#FFFFFF"
        )
    studentsCard.pack(pady = 20, padx = 20)
    studentsCard.pack_propagate(False)
    studentsCardTitle = customtkinter.CTkLabel(
        studentsCard,
        text = "Total Students",
        font = ("Segoe UI", 18, "bold")
        )
    studentsCardTitle.pack(pady = 15)
    studentsCount = customtkinter.CTkLabel(
        studentsCard,
        text = "20",
        font = ("Segoe UI", 32, "bold")
        )
    studentsCount.pack(pady = 5)
title = customtkinter.CTkLabel(
    sidebar,
    text = "School System",
    fg_color = "#241B35",
    text_color = "#E6DDF5",
    font = ("Segoe UI", 27, "bold")
    )
title.pack(pady = 25)
studentsButton = customtkinter.CTkButton(
    sidebar,
    text = "Students",
    fg_color = "#3D2B50",
    text_color = "#E6DDF5",
    hover_color = "#5A3D72",
    corner_radius = 18,
    height = 40,
    font = ("Segoe UI", 17, "bold"),
    width = 180,
    cursor = "hand2"
    )
studentsButton.pack(pady = 8, padx = 15)
teachersButton = customtkinter.CTkButton(
    sidebar,
    text = "Teachers",
    fg_color = "#3D2B50",
    text_color = "#E6DDF5",
    hover_color = "#5A3D72",
    corner_radius = 18,
    height = 40,
    font = ("Segoe UI", 17, "bold"),
    width = 180,
    cursor = "hand2"
    )
teachersButton.pack(pady = 8, padx = 15)
classesButton = customtkinter.CTkButton(
    sidebar,
    text = "Classes",
    fg_color = "#3D2B50",
    text_color = "#E6DDF5",
    hover_color = "#5A3D72",
    corner_radius = 18,
    height = 40,
    font = ("Segoe UI", 17, "bold"),
    width = 180,
    cursor = "hand2"
    )
classesButton.pack(pady = 8, padx = 15)
subjectsButton = customtkinter.CTkButton(
    sidebar,
    text = "Subjects",
    fg_color = "#3D2B50",
    text_color = "#E6DDF5",
    hover_color = "#5A3D72",
    corner_radius = 18,
    height = 40,
    font = ("Segoe UI", 17, "bold"),
    width = 180,
    cursor = "hand2"
    )
subjectsButton.pack(pady = 8, padx = 15)
showDashboard()
window.mainloop()

