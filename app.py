from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    plan = None

    if request.method == "POST":
        level = request.form.get("level")
        goal = request.form.get("goal").lower()
        time = request.form.get("time")
        style = request.form.get("style")

        # ---------- WEB DEVELOPMENT ----------
        if "web" in goal:
            if level in ["Non-coder", "Beginner"]:
                plan = f"""
Web Development – Beginner Plan

Skills: HTML, CSS

Day 1: What is the Web?
Task: Understand how websites work

Day 2: HTML Basics
Task: Create a simple webpage

Day 3: CSS Basics
Task: Style the webpage

Day 4: Layouts
Task: Flexbox & basic layouts

Day 5: Mini Project
Task: Personal portfolio page
"""

            elif level == "Intermediate":
                plan = f"""
Web Development – Intermediate Plan

Skills: JavaScript

Day 1: JavaScript Basics
Task: Variables & functions

Day 2: DOM Manipulation
Task: Button click events

Day 3: Forms & Validation
Task: Validate user input

Day 4: Async JS
Task: Fetch API basics

Day 5: Mini Project
Task: Interactive website
"""

            else:  # Advanced
                plan = f"""
Web Development – Advanced Plan

Skills: APIs, Frameworks

Day 1: REST APIs
Task: Understand API flow

Day 2: Backend Integration
Task: Connect frontend to API

Day 3: Framework Intro
Task: React or Flask basics

Day 4: Authentication
Task: Login system

Day 5: Capstone Project
Task: Full-stack web app
"""

        # ---------- PYTHON FULL STACK ----------
        elif "python" in goal:
            if level in ["Non-coder", "Beginner"]:
                plan = f"""
Python Full Stack – Beginner Plan

Day 1: What is Python?
Task: Install Python & run code

Day 2: Variables & Data Types
Task: Store user data

Day 3: Conditions
Task: If-else programs

Day 4: Loops
Task: Print patterns

Day 5: Mini Project
Task: Simple calculator
"""

            elif level == "Intermediate":
                plan = f"""
Python Full Stack – Intermediate Plan

Day 1: Functions
Task: Write reusable code

Day 2: Data Structures
Task: Lists & dictionaries

Day 3: OOP Concepts
Task: Classes & objects

Day 4: Flask Basics
Task: Simple web app

Day 5: Mini Project
Task: CRUD application
"""

            else:  # Advanced
                plan = f"""
Python Full Stack – Advanced Plan

Day 1: DSA
Task: Arrays & strings

Day 2: Advanced Algorithms
Task: Sorting & searching

Day 3: Databases
Task: SQL + ORM

Day 4: APIs
Task: REST API with Flask

Day 5: Capstone Project
Task: Production-ready backend
"""

        # ---------- JAVA DEVELOPMENT ----------
        elif "java" in goal:
            if level in ["Non-coder", "Beginner"]:
                plan = f"""
Java – Beginner Plan

Day 1: Java Basics
Task: Hello World

Day 2: Variables & Data Types
Task: Simple calculations

Day 3: Conditions
Task: If-else programs

Day 4: Loops
Task: Number patterns

Day 5: Mini Project
Task: Simple console app
"""

            elif level == "Intermediate":
                plan = f"""
Java – Intermediate Plan

Day 1: OOP Concepts
Task: Classes & objects

Day 2: Inheritance
Task: Extend classes

Day 3: Collections
Task: List & Map

Day 4: Exception Handling
Task: Try-catch

Day 5: Mini Project
Task: Java-based application
"""

            else:
                plan = f"""
Java – Advanced Plan

Day 1: DSA
Task: Stack & Queue

Day 2: Advanced DSA
Task: Trees & Graphs

Day 3: Spring Boot
Task: REST API

Day 4: Database Integration
Task: JPA & Hibernate

Day 5: Capstone Project
Task: Enterprise Java app
"""

        # ---------- AI / ML ----------
        elif "ai" in goal or "machine" in goal:
            if level in ["Non-coder", "Beginner"]:
                plan = f"""
AI – Beginner Plan

Day 1: What is AI?
Task: Understand AI concepts

Day 2: Python for AI
Task: Basic Python syntax

Day 3: Data Handling
Task: NumPy basics

Day 4: Visualization
Task: Matplotlib basics

Day 5: Mini Project
Task: Simple data analysis
"""

            elif level == "Intermediate":
                plan = f"""
AI – Intermediate Plan

Day 1: Machine Learning Basics
Task: Supervised learning

Day 2: Algorithms
Task: Linear regression

Day 3: Model Training
Task: Train/test split

Day 4: Evaluation
Task: Accuracy & metrics

Day 5: Mini Project
Task: ML prediction model
"""

            else:
                plan = f"""
AI – Advanced Plan

Day 1: Deep Learning
Task: Neural networks

Day 2: Frameworks
Task: TensorFlow or PyTorch

Day 3: NLP / CV
Task: Text or image models

Day 4: Model Deployment
Task: API for ML model

Day 5: Capstone Project
Task: End-to-end AI system
"""

        else:
            plan = "Please enter a valid learning goal (Web, Python, Java, AI)."

    return render_template("index.html", plan=plan)

if __name__ == "__main__":
    print("Starting Flask server...")
    app.run(debug=True)
