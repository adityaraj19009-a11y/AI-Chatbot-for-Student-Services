
import tkinter as tk
from tkinter import scrolledtext, messagebox
from datetime import datetime
import re

# ==========================================================
# AI STUDENT SUPPORT CHATBOT
# Python + Tkinter + Basic NLP
# ==========================================================


# ==========================================================
# SUBJECT DATABASE
# ==========================================================

SUBJECTS = {

    "1st Semester": {

        "IT": [
            "Engineering Mathematics-I",
            "Engineering Physics",
            "Programming for Problem Solving",
            "Engineering Chemistry",
            "Basic Electrical Engineering"
        ],

        "CSE": [
            "Engineering Mathematics-I",
            "Engineering Physics",
            "Programming for Problem Solving",
            "Engineering Chemistry",
            "Basic Electrical Engineering"
        ],

        "ME": [
            "Engineering Mathematics-I",
            "Engineering Physics",
            "Engineering Graphics",
            "Workshop Practice",
            "Basic Electrical Engineering"
        ],

        "CE": [
            "Engineering Mathematics-I",
            "Engineering Physics",
            "Engineering Chemistry",
            "Engineering Graphics",
            "Basic Civil Engineering"
        ],

        "EE": [
            "Engineering Mathematics-I",
            "Engineering Physics",
            "Basic Electrical Engineering",
            "Engineering Graphics",
            "Workshop Practice"
        ],

        "CHE": [
            "Engineering Mathematics-I",
            "Engineering Chemistry",
            "Engineering Physics",
            "Engineering Graphics",
            "Workshop Practice"
        ]
    },


    "2nd Semester": {

        "IT": [
            "Engineering Mathematics-II",
            "Data Structures",
            "Object Oriented Programming",
            "Digital Logic",
            "Computer Organization"
        ],

        "CSE": [
            "Engineering Mathematics-II",
            "Data Structures",
            "Object Oriented Programming",
            "Digital Logic",
            "Computer Organization"
        ],

        "ME": [
            "Engineering Mathematics-II",
            "Engineering Mechanics",
            "Material Science",
            "Manufacturing Process",
            "Thermodynamics"
        ],

        "CE": [
            "Engineering Mathematics-II",
            "Surveying",
            "Building Materials",
            "Engineering Mechanics",
            "Fluid Mechanics"
        ],

        "EE": [
            "Engineering Mathematics-II",
            "Electrical Circuits",
            "Electronic Devices",
            "Network Analysis",
            "Engineering Mechanics"
        ],

        "CHE": [
            "Engineering Mathematics-II",
            "Chemical Process Calculations",
            "Fluid Mechanics",
            "Material Science",
            "Thermodynamics"
        ]
    },


    "3rd Semester": {

        "IT": [
            "Data Structures",
            "Object Oriented Programming",
            "Database Management System",
            "Computer Organization",
            "Discrete Mathematics"
        ],

        "CSE": [
            "Data Structures",
            "Object Oriented Programming",
            "Database Management System",
            "Computer Organization",
            "Discrete Mathematics"
        ],

        "ME": [
            "Thermodynamics",
            "Strength of Materials",
            "Manufacturing Technology",
            "Machine Drawing",
            "Fluid Mechanics"
        ],

        "CE": [
            "Structural Analysis",
            "Concrete Technology",
            "Fluid Mechanics",
            "Transportation Engineering",
            "Surveying-II"
        ],

        "EE": [
            "Electrical Machines-I",
            "Power Systems-I",
            "Analog Electronics",
            "Signals & Systems",
            "Network Analysis-II"
        ],

        "CHE": [
            "Heat Transfer",
            "Mass Transfer",
            "Chemical Technology",
            "Mechanical Operations",
            "Process Calculations"
        ]
    },


    "4th Semester": {

        "IT": [
            "Operating System",
            "Computer Networks",
            "Software Engineering",
            "Web Technology",
            "Theory of Computation"
        ],

        "CSE": [
            "Operating System",
            "Computer Networks",
            "Software Engineering",
            "Web Technology",
            "Theory of Computation"
        ],

        "ME": [
            "Machine Design-I",
            "Heat Transfer",
            "Theory of Machines",
            "Industrial Engineering",
            "Fluid Machines"
        ],

        "CE": [
            "Design of Concrete Structures",
            "Geotechnical Engineering",
            "Environmental Engineering",
            "Hydrology",
            "Transportation Engineering-II"
        ],

        "EE": [
            "Electrical Machines-II",
            "Control Systems",
            "Power Electronics",
            "Digital Electronics",
            "Power Systems-II"
        ],

        "CHE": [
            "Chemical Reaction Engineering",
            "Process Instrumentation",
            "Heat Transfer-II",
            "Mass Transfer-II",
            "Fluid Flow Operations"
        ]
    },


    "5th Semester": {

        "IT": [
            "Artificial Intelligence",
            "Machine Learning",
            "Computer Graphics",
            "Compiler Design",
            "Web Development"
        ],

        "CSE": [
            "Artificial Intelligence",
            "Machine Learning",
            "Computer Graphics",
            "Compiler Design",
            "Web Development"
        ],

        "ME": [
            "CAD/CAM",
            "Refrigeration & Air Conditioning",
            "Machine Design-II",
            "Robotics",
            "Industrial Automation"
        ],

        "CE": [
            "Steel Structures",
            "Environmental Engineering-II",
            "Construction Management",
            "Irrigation Engineering",
            "Foundation Engineering"
        ],

        "EE": [
            "Power System Protection",
            "Microprocessors",
            "Control Engineering",
            "Renewable Energy",
            "Electrical Measurements"
        ],

        "CHE": [
            "Process Control",
            "Petroleum Refining",
            "Polymer Technology",
            "Industrial Safety",
            "Transport Phenomena"
        ]
    },


    "6th Semester": {

        "IT": [
            "Cloud Computing",
            "Cyber Security",
            "Data Mining",
            "Mobile Application Development",
            "Software Testing"
        ],

        "CSE": [
            "Cloud Computing",
            "Cyber Security",
            "Data Mining",
            "Mobile Application Development",
            "Software Testing"
        ],

        "ME": [
            "Finite Element Analysis",
            "Automobile Engineering",
            "Production Planning",
            "Quality Control",
            "Mechatronics"
        ],

        "CE": [
            "Bridge Engineering",
            "Earthquake Engineering",
            "Advanced Surveying",
            "Highway Engineering",
            "Water Resources Engineering"
        ],

        "EE": [
            "High Voltage Engineering",
            "Electric Drives",
            "Power System Analysis",
            "Embedded Systems",
            "Industrial Electronics"
        ],

        "CHE": [
            "Biochemical Engineering",
            "Environmental Engineering",
            "Process Dynamics",
            "Plant Design",
            "Process Equipment Design"
        ]
    },


    "7th Semester": {

        "IT": [
            "Artificial Intelligence",
            "Information Security",
            "Distributed Systems",
            "Major Project-I",
            "Professional Elective-I"
        ],

        "CSE": [
            "Artificial Intelligence",
            "Information Security",
            "Distributed Systems",
            "Major Project-I",
            "Professional Elective-I"
        ],

        "ME": [
            "Major Project-I",
            "Industrial Engineering",
            "Advanced Manufacturing",
            "Professional Elective-I",
            "Professional Elective-II"
        ],

        "CE": [
            "Major Project-I",
            "Construction Planning",
            "Advanced Structural Design",
            "Professional Elective-I",
            "Professional Elective-II"
        ],

        "EE": [
            "Major Project-I",
            "Smart Grid",
            "Power Quality",
            "Professional Elective-I",
            "Professional Elective-II"
        ],

        "CHE": [
            "Major Project-I",
            "Process Optimization",
            "Industrial Management",
            "Professional Elective-I",
            "Professional Elective-II"
        ]
    },


    "8th Semester": {

        "IT": [
            "Major Project-II",
            "Industrial Training",
            "Advanced AI",
            "Professional Elective-II",
            "Seminar"
        ],

        "CSE": [
            "Major Project-II",
            "Industrial Training",
            "Advanced AI",
            "Professional Elective-II",
            "Seminar"
        ],

        "ME": [
            "Major Project-II",
            "Industrial Training",
            "Professional Elective-III",
            "Seminar",
            "Internship"
        ],

        "CE": [
            "Major Project-II",
            "Industrial Training",
            "Professional Elective-III",
            "Seminar",
            "Internship"
        ],

        "EE": [
            "Major Project-II",
            "Industrial Training",
            "Professional Elective-III",
            "Seminar",
            "Internship"
        ],

        "CHE": [
            "Major Project-II",
            "Industrial Training",
            "Professional Elective-III",
            "Seminar",
            "Internship"
        ]
    }
}


# ==========================================================
# SUBJECT INFORMATION
# ==========================================================

SUBJECT_INFO = {

    "data structures":
        """📚 Data Structures

Important Topics:

• Arrays
• Linked Lists
• Stack
• Queue
• Trees
• Graphs
• Searching
• Sorting""",

    "object oriented programming":
        """💻 Object Oriented Programming

Main Concepts:

• Classes
• Objects
• Encapsulation
• Inheritance
• Polymorphism
• Abstraction""",

    "database management system":
        """🗄️ Database Management System

Important Topics:

• SQL
• ER Model
• Keys
• Normalization
• Transactions
• Indexing""",

    "computer organization":
        """🖥️ Computer Organization

Important Topics:

• CPU
• ALU
• Registers
• Memory
• Instruction Cycle
• I/O Organization""",

    "discrete mathematics":
        """🔢 Discrete Mathematics

Topics:

• Sets
• Logic
• Relations
• Functions
• Graph Theory
• Combinatorics""",

    "operating system":
        """⚙️ Operating System

Important Topics:

• Processes
• Threads
• CPU Scheduling
• Deadlocks
• Memory Management
• File System""",

    "computer networks":
        """🌐 Computer Networks

Important Topics:

• OSI Model
• TCP/IP
• IP Addressing
• Routing
• Network Protocols""",

    "artificial intelligence":
        """🤖 Artificial Intelligence

AI enables computers to perform tasks that normally require human intelligence.

Examples:

• Chatbots
• Expert Systems
• Computer Vision
• Speech Recognition""",

    "machine learning":
        """🧠 Machine Learning

Machine Learning allows computers to learn patterns from data.

Types:

• Supervised Learning
• Unsupervised Learning
• Reinforcement Learning"""
}


# ==========================================================
# TEXT PROCESSING
# ==========================================================

def clean_text(text):

    text = text.lower()

    text = re.sub(
        r"[^a-z0-9\s]",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# ==========================================================
# DETECT SEMESTER
# ==========================================================

def detect_semester(text):

    text = clean_text(text)

    semester_words = {

        "1st Semester": ["1st", "first", "1"],

        "2nd Semester": ["2nd", "second", "2"],

        "3rd Semester": ["3rd", "third", "3"],

        "4th Semester": ["4th", "fourth", "4"],

        "5th Semester": ["5th", "fifth", "5"],

        "6th Semester": ["6th", "sixth", "6"],

        "7th Semester": ["7th", "seventh", "7"],

        "8th Semester": ["8th", "eighth", "8"]
    }

    if (
        "semester" not in text
        and "sem" not in text
    ):
        return None

    for semester, words in semester_words.items():

        for word in words:

            if word in text:

                return semester

    return None


# ==========================================================
# DETECT BRANCH
# ==========================================================

def detect_branch(text):

    text = clean_text(text)

    if (
        "information technology" in text
        or "it student" in text
        or "branch is it" in text
    ):
        return "IT"

    if (
        "computer science" in text
        or "cse" in text
    ):
        return "CSE"

    if (
        "mechanical" in text
        or "mechanical engineering" in text
        or "me student" in text
    ):
        return "ME"

    if (
        "civil" in text
        or "civil engineering" in text
        or "ce student" in text
    ):
        return "CE"

    if (
        "electrical" in text
        or "electrical engineering" in text
        or "ee student" in text
    ):
        return "EE"

    if (
        "chemical" in text
        or "chemical engineering" in text
        or "che student" in text
    ):
        return "CHE"

    return None


# ==========================================================
# SHOW SUBJECTS
# ==========================================================

def show_subjects_text(
    semester,
    branch
):

    subjects = SUBJECTS.get(
        semester,
        {}
    ).get(
        branch,
        []
    )

    if not subjects:

        return (
            "❌ Sorry, subject information "
            "is not available."
        )

    branch_names = {

        "IT": "Information Technology",

        "CSE": "Computer Science & Engineering",

        "ME": "Mechanical Engineering",

        "CE": "Civil Engineering",

        "EE": "Electrical Engineering",

        "CHE": "Chemical Engineering"
    }

    result = (
        f"🎓 {semester}\n"
        f"🏫 {branch_names[branch]} ({branch})\n\n"
        "📚 Your Subjects:\n\n"
    )

    for i, subject in enumerate(
        subjects,
        1
    ):

        result += (
            f"{i}. {subject}\n"
        )

    result += (
        "\n💡 Tip: Type a subject name "
        "to learn more about it."
    )

    return result


# ==========================================================
# CHATBOT RESPONSE
# ==========================================================

def chatbot_response(message):

    text = clean_text(message)

    semester = detect_semester(text)

    branch = detect_branch(text)

    # Semester + branch

    if semester and branch:

        return show_subjects_text(
            semester,
            branch
        )

    # Subject request

    if (
        "subject" in text
        or "subjects" in text
    ):

        if semester:

            if branch is None:

                branch = "IT"

            return show_subjects_text(
                semester,
                branch
            )

        return (
            "🎓 Please select your "
            "semester and branch above.\n\n"
            "Example:\n"
            "👉 What are my 3rd semester "
            "Mechanical subjects?"
        )

    # Subject information

    for subject in SUBJECT_INFO:

        if subject in text:

            return SUBJECT_INFO[subject]

    # Common aliases

    aliases = {

        "dbms":
            "database management system",

        "dsa":
            "data structures",

        "data structure":
            "data structures",

        "oop":
            "object oriented programming",

        "oops":
            "object oriented programming",

        "os":
            "operating system",

        "cn":
            "computer networks",

        "ai":
            "artificial intelligence",

        "ml":
            "machine learning"
    }

    for alias, subject in aliases.items():

        if alias in text:

            return SUBJECT_INFO[subject]

    # Greetings

    if any(
        word in text
        for word in [
            "hello",
            "hi",
            "hey"
        ]
    ):

        return (
            "Hello! 👋\n\n"
            "Welcome to AI Student Support.\n\n"
            "I can help you with:\n\n"
            "📚 Subjects\n"
            "📝 Exams\n"
            "💼 Placements\n"
            "🎯 Career\n"
            "💡 Projects\n"
            "🤖 AI / ML"
        )

    # Exams

    if (
        "exam tips" in text
        or "prepare for exam" in text
    ):

        return (
            "📝 Exam Preparation Tips\n\n"
            "1️⃣ Understand the concepts.\n"
            "2️⃣ Make short notes.\n"
            "3️⃣ Practice previous questions.\n"
            "4️⃣ Revise important topics.\n"
            "5️⃣ Practice writing answers."
        )

    if "exam" in text:

        return (
            "📝 Exam Guidance\n\n"
            "• Revise important topics\n"
            "• Practice previous questions\n"
            "• Make short notes\n"
            "• Manage your time"
        )

    # Attendance

    if "attendance" in text:

        return (
            "📊 Attendance Information\n\n"
            "Maintain the minimum attendance "
            "required by your college.\n\n"
            "You can use the Attendance "
            "Calculator below."
        )

    # Placement

    if (
        "placement" in text
        or "job" in text
    ):

        return (
            "💼 Placement Guidance\n\n"
            "Focus on:\n\n"
            "• Technical Skills\n"
            "• Programming\n"
            "• Core Subjects\n"
            "• Aptitude\n"
            "• Communication Skills\n"
            "• Projects"
        )

    # Career

    if "career" in text:

        return (
            "🎯 Career Guidance\n\n"
            "Choose a career according to "
            "your branch and interests.\n\n"
            "💻 Software Development\n"
            "🤖 AI / ML\n"
            "📊 Data Science\n"
            "🏗️ Core Engineering\n"
            "☁️ Cloud Computing\n"
            "🛡️ Cyber Security"
        )

    # Resume

    if (
        "resume" in text
        or "cv" in text
    ):

        return (
            "📄 Resume Tips\n\n"
            "A student resume should contain:\n\n"
            "• Education\n"
            "• Technical Skills\n"
            "• Projects\n"
            "• Certifications\n"
            "• Achievements\n"
            "• Contact Information"
        )

    # Interview

    if "interview" in text:

        return (
            "🎤 Interview Preparation\n\n"
            "Prepare:\n\n"
            "• Technical Questions\n"
            "• Core Subjects\n"
            "• Aptitude\n"
            "• HR Questions\n"
            "• Communication\n"
            "• Project Explanation"
        )

    # Project

    if (
        "project" in text
        or "pbl" in text
    ):

        return (
            "💡 Project Development Steps\n\n"
            "1️⃣ Select a problem\n"
            "2️⃣ Define objectives\n"
            "3️⃣ Select technology\n"
            "4️⃣ Develop the project\n"
            "5️⃣ Test the project\n"
            "6️⃣ Prepare documentation\n"
            "7️⃣ Prepare PPT and Viva"
        )

    # Python

    if "python" in text:

        return (
            "🐍 Python\n\n"
            "Python is a beginner-friendly "
            "programming language widely used "
            "in AI, ML, Data Science and Web Development."
        )

    # AI

    if (
        text == "ai"
        or "artificial intelligence" in text
    ):

        return (
            "🤖 Artificial Intelligence\n\n"
            "AI is a field of computer science "
            "that enables machines to perform "
            "tasks requiring human-like intelligence.\n\n"
            "Examples:\n"
            "• Chatbots\n"
            "• Recommendation Systems\n"
            "• Computer Vision"
        )

    # ML

    if (
        "machine learning" in text
        or text == "ml"
    ):

        return SUBJECT_INFO[
            "machine learning"
        ]

    # Thanks

    if "thank" in text:

        return (
            "You're welcome! 😊\n\n"
            "I'm always happy to help."
        )

    # Bye

    if "bye" in text:

        return (
            "Goodbye! 👋\n\n"
            "Have a great day!"
        )

    # Unknown question

    return (
        "I'm not able to understand "
        "that question yet. 😕\n\n"
        "Try asking:\n\n"
        "📚 What are my subjects?\n"
        "📝 Give me exam tips\n"
        "💼 Tell me about placement\n"
        "🎯 Give me career guidance\n"
        "💡 Give me project guidance\n"
        "🤖 What is AI?"
    )


# ==========================================================
# ADD CHAT MESSAGE
# ==========================================================

def add_message(
    sender,
    message
):

    chat_area.config(
        state="normal"
    )

    current_time = datetime.now().strftime(
        "%I:%M %p"
    )

    if sender == "You":

        bubble = tk.Frame(
            chat_area,
            bg="#DDE8FF",
            padx=15,
            pady=10
        )

        tk.Label(
            bubble,
            text="You",
            bg="#DDE8FF",
            fg="#234A91",
            font=("Arial", 9, "bold")
        ).pack(
            anchor="w"
        )

        tk.Label(
            bubble,
            text=message,
            bg="#DDE8FF",
            fg="#172B4D",
            font=("Arial", 11),
            wraplength=650,
            justify="left"
        ).pack(
            anchor="w"
        )

        tk.Label(
            bubble,
            text=current_time,
            bg="#DDE8FF",
            fg="#72809A",
            font=("Arial", 8)
        ).pack(
            anchor="e"
        )

    else:

        bubble = tk.Frame(
            chat_area,
            bg="#F4F6FA",
            padx=15,
            pady=10
        )

        tk.Label(
            bubble,
            text="🤖 AI Assistant",
            bg="#F4F6FA",
            fg="#3155A6",
            font=("Arial", 9, "bold")
        ).pack(
            anchor="w"
        )

        tk.Label(
            bubble,
            text=message,
            bg="#F4F6FA",
            fg="#202124",
            font=("Arial", 11),
            wraplength=650,
            justify="left"
        ).pack(
            anchor="w"
        )

        tk.Label(
            bubble,
            text=current_time,
            bg="#F4F6FA",
            fg="#777777",
            font=("Arial", 8)
        ).pack(
            anchor="e"
        )

    chat_area.window_create(
        "end",
        window=bubble
    )

    chat_area.insert(
        "end",
        "\n\n"
    )

    chat_area.config(
        state="disabled"
    )

    chat_area.see("end")


# ==========================================================
# SEND MESSAGE
# ==========================================================

def send_message(event=None):

    message = entry.get().strip()

    if not message:

        return

    if message == "Type your message here...":

        return

    add_message(
        "You",
        message
    )

    reply = chatbot_response(
        message
    )

    add_message(
        "Bot",
        reply
    )

    entry.delete(
        0,
        tk.END
    )

    entry.focus()


# ==========================================================
# QUICK QUESTIONS
# ==========================================================

def quick_question(question):

    entry.delete(
        0,
        tk.END
    )

    entry.insert(
        0,
        question
    )

    send_message()


# ==========================================================
# SHOW SUBJECTS BUTTON
# ==========================================================

def show_subjects():

    semester = semester_var.get()

    branch = branch_var.get()

    if semester == "Select Semester":

        add_message(
            "Bot",
            "⚠️ Please select your semester first."
        )

        return

    if branch == "Select Branch":

        add_message(
            "Bot",
            "⚠️ Please select your branch first."
        )

        return

    add_message(
        "You",
        f"Show subjects for {semester} {branch}"
    )

    add_message(
        "Bot",
        show_subjects_text(
            semester,
            branch
        )
    )


# ==========================================================
# CLEAR CHAT
# ==========================================================

def clear_chat():

    chat_area.config(
        state="normal"
    )

    chat_area.delete(
        "1.0",
        tk.END
    )

    chat_area.config(
        state="disabled"
    )

    add_message(
        "Bot",
        "Hello! 👋 Welcome to AI Student Support.\n\n"
        "How can I help you today?"
    )


# ==========================================================
# PERCENTAGE CALCULATOR
# ==========================================================

def calculate_percentage():

    try:

        obtained = float(
            obtained_entry.get()
        )

        total = float(
            total_entry.get()
        )

        if (
            total <= 0
            or obtained < 0
            or obtained > total
        ):

            raise ValueError

        percentage = (
            obtained / total
        ) * 100

        add_message(
            "Bot",
            f"🧮 Percentage Calculator\n\n"
            f"Marks: {obtained:g}/{total:g}\n"
            f"Percentage: {percentage:.2f}%"
        )

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Please enter valid marks."
        )


# ==========================================================
# ATTENDANCE CALCULATOR
# ==========================================================

def calculate_attendance():

    try:

        attended = float(
            attended_entry.get()
        )

        total = float(
            conducted_entry.get()
        )

        if (
            total <= 0
            or attended < 0
            or attended > total
        ):

            raise ValueError

        percentage = (
            attended / total
        ) * 100

        if percentage >= 75:

            status = "✅ Your attendance is good."

        else:

            status = (
                "⚠️ Your attendance is below 75%."
            )

        add_message(
            "Bot",
            f"📊 Attendance Calculator\n\n"
            f"Attended: {attended:g}/{total:g}\n"
            f"Attendance: {percentage:.2f}%\n\n"
            f"{status}"
        )

    except ValueError:

        messagebox.showerror(
            "Invalid Input",
            "Please enter valid attendance values."
        )


# ==========================================================
# MAIN WINDOW
# ==========================================================

root = tk.Tk()

root.title(
    "AI Student Support"
)

root.geometry(
    "1150x880"
)

root.minsize(
    950,
    720
)

root.configure(
    bg="#E9EEF7"
)


# ==========================================================
# HEADER
# ==========================================================

header = tk.Frame(
    root,
    bg="#172B5C",
    height=90
)

header.pack(
    fill="x"
)

header.pack_propagate(
    False
)


tk.Label(
    header,
    text="🤖",
    font=("Arial", 30),
    bg="#172B5C",
    fg="white"
).pack(
    side="left",
    padx=(28, 12)
)


title_frame = tk.Frame(
    header,
    bg="#172B5C"
)

title_frame.pack(
    side="left"
)


tk.Label(
    title_frame,
    text="AI Student Support",
    font=("Arial", 21, "bold"),
    bg="#172B5C",
    fg="white"
).pack(
    anchor="w",
    pady=(10, 0)
)


tk.Label(
    title_frame,
    text="● Online   •   Intelligent Student Assistant",
    font=("Arial", 9),
    bg="#172B5C",
    fg="#8FF0B2"
).pack(
    anchor="w"
)


tk.Button(
    header,
    text="🗑 Clear Chat",
    command=clear_chat,
    bg="white",
    fg="#263C7A",
    activebackground="#E8EDF8",
    relief="flat",
    font=("Arial", 9, "bold"),
    padx=15,
    pady=7
).pack(
    side="right",
    padx=25
)


# ==========================================================
# ACADEMIC PROFILE
# ==========================================================

profile = tk.Frame(
    root,
    bg="white",
    padx=20,
    pady=13,
    highlightbackground="#D5DCEB",
    highlightthickness=1
)

profile.pack(
    fill="x",
    padx=25,
    pady=(15, 0)
)


tk.Label(
    profile,
    text="🎓  Academic Profile",
    font=("Arial", 11, "bold"),
    bg="white",
    fg="#263C7A"
).grid(
    row=0,
    column=0,
    columnspan=6,
    sticky="w",
    pady=(0, 10)
)


tk.Label(
    profile,
    text="Semester",
    font=("Arial", 9, "bold"),
    bg="white",
    fg="#555555"
).grid(
    row=1,
    column=0,
    padx=(0, 5)
)


semester_var = tk.StringVar(
    value="Select Semester"
)


tk.OptionMenu(
    profile,
    semester_var,
    *SUBJECTS.keys()
).grid(
    row=1,
    column=1,
    padx=8
)


tk.Label(
    profile,
    text="Branch",
    font=("Arial", 9, "bold"),
    bg="white",
    fg="#555555"
).grid(
    row=1,
    column=2,
    padx=(20, 5)
)


branch_var = tk.StringVar(
    value="Select Branch"
)


tk.OptionMenu(
    profile,
    branch_var,
    "IT",
    "CSE",
    "ME",
    "CE",
    "EE",
    "CHE"
).grid(
    row=1,
    column=3,
    padx=8
)


tk.Button(
    profile,
    text="📚  Show Subjects",
    command=show_subjects,
    bg="#3155A6",
    fg="white",
    activebackground="#263F82",
    relief="flat",
    font=("Arial", 9, "bold"),
    padx=15,
    pady=7
).grid(
    row=1,
    column=4,
    padx=15
)


# ==========================================================
# CHAT AREA
# ==========================================================

chat_container = tk.Frame(
    root,
    bg="white",
    highlightbackground="#D5DCEB",
    highlightthickness=1
)

chat_container.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=14
)


chat_area = scrolledtext.ScrolledText(
    chat_container,
    bg="white",
    fg="#202124",
    font=("Arial", 11),
    wrap=tk.WORD,
    relief="flat",
    borderwidth=0,
    padx=18,
    pady=15
)

chat_area.pack(
    fill="both",
    expand=True
)

chat_area.config(
    state="disabled"
)


add_message(
    "Bot",
    "Hello! 👋 Welcome to AI Student Support.\n\n"
    "I can help you with subjects, exams, "
    "projects, placements, career and AI/ML.\n\n"
    "Select your semester and branch above "
    "or type your question below."
)


# ==========================================================
# QUICK QUESTIONS
# ==========================================================

quick_frame = tk.Frame(
    root,
    bg="#E9EEF7"
)

quick_frame.pack(
    fill="x",
    padx=25
)


tk.Label(
    quick_frame,
    text="⚡ Quick Questions",
    font=("Arial", 9, "bold"),
    bg="#E9EEF7",
    fg="#65708A"
).pack(
    anchor="w",
    pady=(0, 5)
)


quick_buttons = [

    ("📚 Subjects", "What are my subjects?"),

    ("📝 Exams", "Give me exam tips"),

    ("💼 Placement", "Tell me about placement"),

    ("🎯 Career", "Give me career guidance"),

    ("💡 Project", "Give me project guidance"),

    ("🤖 AI", "What is AI?"),

    ("🧠 ML", "What is machine learning?"),

    ("📄 Resume", "Give me resume tips")

]


for button_text, question in quick_buttons:

    tk.Button(
        quick_frame,
        text=button_text,
        command=lambda q=question:
        quick_question(q),
        bg="white",
        fg="#263C7A",
        activebackground="#E4EBFA",
        relief="flat",
        font=("Arial", 9, "bold"),
        padx=10,
        pady=6
    ).pack(
        side="left",
        padx=(0, 6),
        pady=4
    )


# ==========================================================
# TYPE BAR
# ==========================================================

input_frame = tk.Frame(
    root,
    bg="#E9EEF7"
)

input_frame.pack(
    fill="x",
    padx=25,
    pady=10
)


entry = tk.Entry(
    input_frame,
    font=("Arial", 12),
    bg="white",
    fg="#888888",
    relief="flat",
    borderwidth=0,
    highlightbackground="#CBD4E5",
    highlightthickness=1
)

entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=13,
    padx=(0, 10)
)


entry.insert(
    0,
    "Type your message here..."
)


def focus_in(event):

    if entry.get() == "Type your message here...":

        entry.delete(
            0,
            tk.END
        )

        entry.config(
            fg="#202124"
        )


def focus_out(event):

    if entry.get() == "":

        entry.insert(
            0,
            "Type your message here..."
        )

        entry.config(
            fg="#888888"
        )


entry.bind(
    "<FocusIn>",
    focus_in
)

entry.bind(
    "<FocusOut>",
    focus_out
)

entry.bind(
    "<Return>",
    send_message
)


tk.Button(
    input_frame,
    text="Send  ➤",
    command=send_message,
    bg="#3155A6",
    fg="white",
    activebackground="#263F82",
    relief="flat",
    font=("Arial", 10, "bold"),
    padx=22,
    pady=10
).pack(
    side="right"
)


# ==========================================================
# STUDENT TOOLS
# ==========================================================

tools = tk.Frame(
    root,
    bg="#E9EEF7"
)

tools.pack(
    fill="x",
    padx=25,
    pady=(0, 8)
)


tk.Label(
    tools,
    text="🧮 Student Tools",
    font=("Arial", 9, "bold"),
    bg="#E9EEF7",
    fg="#65708A"
).pack(
    side="left",
    padx=(0, 12)
)


# Percentage

tk.Label(
    tools,
    text="Marks",
    bg="#E9EEF7"
).pack(
    side="left"
)


obtained_entry = tk.Entry(
    tools,
    width=7
)

obtained_entry.pack(
    side="left",
    padx=3
)


tk.Label(
    tools,
    text="/",
    bg="#E9EEF7"
).pack(
    side="left"
)


total_entry = tk.Entry(
    tools,
    width=7
)

total_entry.pack(
    side="left",
    padx=3
)


tk.Button(
    tools,
    text="Percentage",
    command=calculate_percentage,
    bg="white",
    fg="#263C7A",
    relief="flat",
    font=("Arial", 8, "bold"),
    padx=8
).pack(
    side="left",
    padx=5
)


# Attendance

tk.Label(
    tools,
    text="Attendance",
    bg="#E9EEF7"
).pack(
    side="left",
    padx=(15, 3)
)


attended_entry = tk.Entry(
    tools,
    width=7
)

attended_entry.pack(
    side="left",
    padx=3
)


tk.Label(
    tools,
    text="/",
    bg="#E9EEF7"
).pack(
    side="left"
)


conducted_entry = tk.Entry(
    tools,
    width=7
)

conducted_entry.pack(
    side="left",
    padx=3
)


tk.Button(
    tools,
    text="Attendance %",
    command=calculate_attendance,
    bg="white",
    fg="#263C7A",
    relief="flat",
    font=("Arial", 8, "bold"),
    padx=8
).pack(
    side="left",
    padx=5
)


# ==========================================================
# FOOTER
# ==========================================================

tk.Label(
    root,
    text="AI Student Support  •  Python + Tkinter  •  Basic NLP",
    bg="#E9EEF7",
    fg="#7A8498",
    font=("Arial", 8)
).pack(
    pady=(0, 7)
)


# ==========================================================
# START APPLICATION
# ==========================================================

entry.focus()

root.mainloop()