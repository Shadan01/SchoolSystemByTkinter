import tkinter
import customtkinter
from PIL import Image
from database import get_connection
from tkcalendar import DateEntry
from tkinter import ttk
connection = get_connection()
print("Database")
window = customtkinter.CTk()
window.title("School Management system")
window.geometry("1150x800")
window.configure(bg="#F5F5F5")
sidebar = customtkinter.CTkFrame(
    window,
    fg_color = "#202020",
    width = 240,
    corner_radius = 20
    )
sidebar.pack(side = "left", fill = "y", padx = 7, pady = 7)
sidebar.pack_propagate(False)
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
        text_color = "#404040",
        )
    dashboardTitle.pack(anchor = "w", pady = (25, 0), padx = 25)
    welcomeLabel = customtkinter.CTkLabel(
        mainContent,
        text = "Welcome back! Here's your school overview",
        font = ("Segoe UI", 13),
        text_color = "#777777"
        )
    welcomeLabel.pack(anchor = "w", pady = (0, 15), padx = 30)
    cardsFrame = customtkinter.CTkFrame(
        mainContent,
        fg_color = "transparent"
        )
    cardsFrame.pack(fill = "x", pady = 15, padx = 20)
    studentsCard = customtkinter.CTkFrame(
        cardsFrame,
        width = 250,
        height = 150,
        corner_radius = 15,
        fg_color = "#3F235B"
        )
    studentsCard.grid(row = 0, column = 0, pady = 10, padx = 10)
    studentsCard.pack_propagate(False)
    studentsCardTitle = customtkinter.CTkLabel(
        studentsCard,
        text = "Total Students",
        font = ("Segoe UI", 18, "bold"),
        text_color = "#F0F0F0"
        )
    studentsCardTitle.pack(pady = 15)
    studentsCount = customtkinter.CTkLabel(
        studentsCard,
        text = "20",
        font = ("Segoe UI", 32, "bold"),
        text_color = "#F0F0F0"
        )
    studentsCount.pack(pady = 5)
    teachersCard = customtkinter.CTkFrame(
        cardsFrame,
        width = 250,
        height = 150,
        corner_radius = 15,
        fg_color = "#3F235B"
        )
    teachersCard.grid(pady = 10, padx = 10, row = 0, column =1)
    teachersCard.pack_propagate(False)
    averageGradesCard = customtkinter.CTkFrame(
        cardsFrame,
        width = 250,
        height = 150,
        corner_radius = 15,
        fg_color = "#3F235B"
        )
    averageGradesCard.grid(pady = 10, padx = 10, row = 0, column =3)
studentData = [
        ["101", "Ahmad", "Ali", "Male", "2008-05-12", "Nablus", "10 A"],
        ["102", "Sandra", "Mohammad", "Female", "2008-07-23", "Hebron", "10 B"],
        ["103", "Fatima", "Yousef", "Female", "2007-01-30", "Hebron", "11 B"],
        ["104", "Aws", "Basim", "Male", "2007-06-11", "Dura", "11 A"]
        ]
def saveStudent(addWindow, studentIDEntry, firstNameEntry, lastNameEntry, genderMenu, dateBirth, addressEntry, classEntry):
    studentID = studentIDEntry.get()
    firstName = firstNameEntry.get()
    lastName = lastNameEntry.get()
    gender = genderMenu.get()
    birthDate = dateBirth.get_date().strftime("%Y-%m-%d")
    address = addressEntry.get()
    studentClass = classEntry.get()
    studentData.append([
        studentID, firstName, lastName, gender, birthDate, address, studentClass
        ])
    showStudents()
    addWindow.destroy()
def openAddStudentWindow():
    addWindow = customtkinter.CTkToplevel(window)
    addWindow.transient(window)
    addWindow.lift()
    addWindow.focus_force()
    addWindow.title("Add Student")
    addWindow.geometry("800x550")
    studentIDEntry = customtkinter.CTkEntry(
        addWindow,
        height = 45,
        placeholder_text = "Student ID..."
        )
    studentIDEntry.pack(anchor = "w", fill = "x", padx = 20, pady = (20, 10))
    firstNameEntry = customtkinter.CTkEntry(
        addWindow,
        placeholder_text = "First Name...",
        height = 45
        )
    firstNameEntry.pack(anchor = "w", padx = 20, pady = 10, fill = "x")
    lastNameEntry = customtkinter.CTkEntry(
        addWindow,
        placeholder_text = "Last Name...",
        height = 45
        )
    lastNameEntry.pack(anchor = "w", padx = 20, pady = 10, fill = "x")
    genderMenu = customtkinter.CTkComboBox(
        addWindow,
        values = ["Female", "Male"],
        #width = 200,
        height = 45,
        )
    genderMenu.set("Select Gender")
    genderMenu.pack(anchor = "w", padx = 20, pady = 10, fill = "x")
    #dateFrame = customtkinter.CTkFrame(
    #    addWindow,
    #    fg_color = "transparent",
    #    corner_radius = 10
    #    )
    #dateFrame.pack(anchor = "w", padx = 20, pady = 10, fill = "x")
    dateStyle = ttk.Style()
    dateStyle.configure(
        "Custom.DateEntry",
        fieldbackground="#FFFFFF",
        background="#604477",
        foreground="#404040",
        borderwidth=0,
        padding=8
        )
    dateBirth = DateEntry(
        addWindow,
        date_pattern = "dd/mm/yyyy",
        #width = 30,
        height = 45,
        style = "Custom.DateEntry",
        background = "#604477",
        foreground = "#FFFFFF",
        borderwidth = 0,
        headersbackground = "#604477",
        headersforeground = "#FFFFFF",
        selectbackground = "#604477",
        selectforeground = "#FFFFFF"
        )
    dateBirth.pack(anchor = "w", padx = 20, pady = 10, fill = "x")
    addressEntry = customtkinter.CTkEntry(
        addWindow,
        placeholder_text = "Address...",
        height = 45
        )
    addressEntry.pack(anchor = "w", padx = 20, pady = 10, fill = "x")
    classEntry = customtkinter.CTkEntry(
        addWindow,
        placeholder_text = "Class...",
        height = 45
        )
    classEntry.pack(anchor = "w", padx = 20, pady = 10, fill = "x")
    saveButton = customtkinter.CTkButton(
        addWindow,
        text = "Save",
        height = 45,
        width =120,
        fg_color = "#355B7A",
        text_color = "#F0F0F0",
        hover_color = "#426F91",
        font = ("Segoe UI", 18, "bold"),
        #anchor = "center",
        corner_radius = 10,
        command = lambda: saveStudent(
            addWindow,
            studentIDEntry,
            firstNameEntry,
            lastNameEntry,
            genderMenu,
            dateBirth,
            addressEntry,
            classEntry
            )
        )
    saveButton.pack(anchor = "se", padx = 20, pady = (30, 10))
def showStudents():
    mainContent.configure(
        fg_color = "#F3F6F9"
        )
    for widget in mainContent.winfo_children():
        widget.destroy()
    addStudentIcon = Image.open("assets/person-plus.png")
    addStudentIcon = customtkinter.CTkImage(
        light_image = addStudentIcon,
        size = (20, 20)
        )
    studentsHeader = customtkinter.CTkFrame(
        mainContent,
        fg_color = "transparent"
        )
    studentsHeader.pack(fill = "x", padx = 10, pady = (30, 25))
    #studentsHeader.pack_propagate(False)
    studentsHeaderTitle = customtkinter.CTkLabel(
        studentsHeader,
        text = "Students Lists:",
        font = ("Segoe UI", 38, "bold"),
        text_color = "#404040"
        )
    studentsHeaderTitle.pack(side = "left")
    addStudentButton = customtkinter.CTkButton(
        studentsHeader,
        text = "Add Student",
        image = addStudentIcon,
        compound = "left",
        fg_color = "#355B7A",
        text_color = "#F0F0F0",
        hover_color = "#426F91",
        corner_radius = 12,
        font = ("Segoe UI", 16, "bold"),
        height = 40,
        width = 100,
        cursor = "hand2",
        command = openAddStudentWindow
        )
    addStudentButton.pack(side = "right")
    searchFrame = customtkinter.CTkFrame(
        mainContent,
        fg_color = "transparent",
        )
    searchFrame.pack(fill = "x", padx = 20, pady = 10)
    searchEntry = customtkinter.CTkEntry(
        searchFrame,
        placeholder_text = "Search students...",
        width = 300,
        height = 38,
        fg_color = "#FFFFFF",
        text_color = "#3F4D5A",
        placeholder_text_color = "#94A3BB",
        border_color = "#CBD5E1",
        corner_radius = 10,
        font = ("Segoe UI", 14)
        )
    searchEntry.pack(side = "left")
    searchButton = customtkinter.CTkButton(
        searchFrame,
        text = "Search",
        fg_color = "#355B7A",
        text_color = "#F0F0F0",
        hover_color = "#426F91",
        corner_radius = 10,
        font = ("Segoe UI", 16, "bold"),
        height = 38,
        width = 100,
        cursor = "hand2"
        )
    searchButton.pack(side = "left", padx = 10)
    studentsTableFrame = customtkinter.CTkFrame(
        mainContent,
        fg_color = "transparent",
        corner_radius = 12
        )
    studentsTableFrame.pack(fill = "both", expand = True, padx = 20, pady = 10)
    tableHeader = customtkinter.CTkFrame(
        studentsTableFrame,
        fg_color = "#C5D8E8",
        corner_radius = 15,
        height = 45,
        #border_width = 0
        )
    tableHeader.pack(fill = "x", padx = 5, pady = 10)
    tableHeader.pack_propagate(False)
    headerContent = customtkinter.CTkFrame(
        tableHeader,
        fg_color = "transparent",
        
        )
    headerContent.pack(fill = "both", expand = True, padx = 8, pady = 8)
    #columnWeights = [1, 2, 2, 1, 2, 2, 1, 2]

    for column in range(8):
        headerContent.grid_columnconfigure(column, weight = 1, uniform = "column")
    studentIDLabel = customtkinter.CTkLabel(
        headerContent,
        anchor = "center",
        text = "Student ID",
        text_color = "#355B7A",
        #fg_color = "transparent",
        font = ("Segoe UI", 14, "bold")
        )
    studentIDLabel.grid(row = 0, column = 0, sticky = "ew", padx = 5)
    firstNameLabel = customtkinter.CTkLabel(
        headerContent,
        anchor = "center",
        text = "First name",
        text_color = "#355B7A",
        font = ("Segoe UI", 14, "bold")
        )
    firstNameLabel.grid(row = 0, column = 1, sticky = "ew")
    lastNameLabel = customtkinter.CTkLabel(
        headerContent,
        anchor = "center",
        text = "Last name",
        text_color = "#355B7A",
        font = ("Segoe UI", 14, "bold")
        )
    lastNameLabel.grid(row = 0, column = 2, sticky = "ew")
    genderLabel = customtkinter.CTkLabel(
        headerContent,
        anchor = "center",
        text = "Gender",
        text_color = "#355B7A",
        font = ("Segoe UI", 14, "bold")
        )
    genderLabel.grid(row = 0, column = 3, sticky = "ew")
    dateOfBirthLabel = customtkinter.CTkLabel(
        headerContent,
        anchor = "center",
        text = "Birth Date",
        text_color = "#355B7A",
        font = ("Segoe UI", 14, "bold")
        )
    dateOfBirthLabel.grid(row = 0, column = 4, sticky = "ew")
    addressLabel = customtkinter.CTkLabel(
        headerContent,
        anchor = "center",
        text = "Address",
        text_color = "#355B7A",
        font = ("Segoe UI", 14, "bold")
        )
    addressLabel.grid(row = 0, column = 5, sticky = "ew")
    classLabel = customtkinter.CTkLabel(
        headerContent,
        anchor = "center",
        text = "Class",
        text_color = "#355B7A",
        font = ("Segoe UI", 14, "bold")
        )
    classLabel.grid(row = 0, column = 6, sticky = "ew")
    actionsLabel = customtkinter.CTkLabel(
        headerContent,
        anchor = "center",
        text = "Actions",
        text_color = "#355B7A",
        font = ("Segoe UI", 14, "bold")
        )
    actionsLabel.grid(row = 0, column = 7, sticky = "ew")
    #separator1 = customtkinter.CTkFrame(
    #    headerContent,
    #    width=1,
    #    height=25,
    #    fg_color="#A8BED1",
    #    corner_radius=0
    #    )
    #separator1.place(relx=0.125, rely=0.5, anchor="center")
    studentsRowsFrame = customtkinter.CTkFrame(
        studentsTableFrame,
        fg_color = "transparent"
        )
    studentsRowsFrame.pack(fill = "both", expand = True, padx = 5, pady = 5)
    for student in studentData:
        #rowColor = "transparent" if studentData.index(student) % 2 == 0 else "#DCE8F2"
        rowColor = "#DCE8F2"
        studentRow = customtkinter.CTkFrame(
            studentsRowsFrame,
            fg_color = rowColor,
            corner_radius = 12,
            height = 45
        )
        studentRow.pack(fill = "x", pady = 5, padx = 8)
        studentRow.pack_propagate(False)
        #columnWeights = [1, 2, 2, 1, 2, 2, 1, 2]
        for column in range(8):
            studentRow.grid_columnconfigure(column, weight = 1, uniform = "column")
        for column, value in enumerate(student):
            studentLabel = customtkinter.CTkLabel(
                studentRow,
                text = value,
                text_color = "#404040",
                font = ("Segoe UI", 14)
                )
            studentLabel.grid(row = 0, column = column, sticky = "ew", padx = 5)
            rowSeparator = customtkinter.CTkFrame(
                studentsRowsFrame,
                height=1,
                fg_color="#AABBCB",
                corner_radius=0
                )
            rowSeparator.pack(fill = "x", padx = 8)
title = customtkinter.CTkLabel(
    sidebar,
    text = "School System",
    fg_color = "#202020",
    text_color = "#F0F0F0",
    font = ("Segoe UI", 27, "bold"),
    width = 200
    )
title.pack(pady = (20, 10))
separator = customtkinter.CTkFrame(
    sidebar,
    width = 190,
    height = 2,
    fg_color = "#E0E0E0"
    )
separator.pack(pady = (4, 27))
separator.pack_propagate(False)
dashboardButton = customtkinter.CTkButton(
    sidebar,
    text = "Dashboard",
    fg_color = "#383838",
    text_color = "#F0F0F0",
    hover_color = "#404040",
    corner_radius = 18,
    height = 47,
    font = ("Segoe UI", 17, "bold"),
    width = 180,
    cursor = "hand2",
    command = showDashboard
    )
dashboardButton.pack(pady = 8, padx = 15)
studentsButton = customtkinter.CTkButton(
    sidebar,
    text = "Students",
    fg_color = "#383838",
    text_color = "#F0F0F0",
    hover_color = "#404040",
    corner_radius = 18,
    height = 47,
    font = ("Segoe UI", 17, "bold"),
    width = 180,
    cursor = "hand2",
    command = showStudents
    )
studentsButton.pack(pady = 8, padx = 15)
teachersButton = customtkinter.CTkButton(
    sidebar,
    text = "Teachers",
    fg_color = "#383838",
    text_color = "#F0F0F0",
    hover_color = "#404040",
    corner_radius = 18,
    height = 47,
    font = ("Segoe UI", 17, "bold"),
    width = 180,
    cursor = "hand2"
    )
teachersButton.pack(pady = 8, padx = 15)
classesButton = customtkinter.CTkButton(
    sidebar,
    text = "Classes",
    fg_color = "#383838",
    text_color = "#F0F0F0",
    hover_color = "#404040",
    corner_radius = 18,
    height = 47,
    font = ("Segoe UI", 17, "bold"),
    width = 180,
    cursor = "hand2"
    )
classesButton.pack(pady = 8, padx = 15)
subjectsButton = customtkinter.CTkButton(
    sidebar,
    text = "Subjects",
    fg_color = "#383838",
    text_color = "#F0F0F0",
    hover_color = "#404040",
    corner_radius = 18,
    height = 47,
    font = ("Segoe UI", 17, "bold"),
    width = 180,
    cursor = "hand2"
    )
subjectsButton.pack(pady = 8, padx = 15)
showDashboard()
window.mainloop()

