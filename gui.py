import matplotlib.pyplot as mp
import tkinter as tk
from tkinter import filedialog
from main import *
window = tk.Tk()
window.title("Data Insight Tool")
window.geometry("700x450")
window.configure(bg="#1e1e1e")

data = []

def clearoutput():
    output.delete(1.0, tk.END)


def load():
    global data
    
    file_path= filedialog.askopenfilename(title="Select Csv file", filetypes=[("Csv files", "*.csv")])
    
    if not file_path:
        return 
    try:
        data = load_data(file_path)
        clearoutput()
        output.insert(tk.END, " Data loaded successfully!\n")
    except Exception as e:
        output.insert(tk.END, f" Error loading data: {e}\n")


def draw_chart():
    if not data:
        clearoutput()
        output.insert(tk.END, "Load data first\n")
        return
    mp.figure()
    mp.bar(range(len(data)), data)
    mp.title("Sales Trend")
    mp.xlabel("Index")
    mp.ylabel("Amount")
    mp.show()
    
def show_report():
    clearoutput()

    if not data:
        output.insert(tk.END, " Load data first\n")
        return

    total = calculate_total(data)
    avg = calculate_average(data)
    high = findMax(data)
    low = findMin(data)

    output.insert(tk.END, " SALES REPORT\n")
    output.insert(tk.END, "----------------------\n")
    output.insert(tk.END, f"Total Sales: {total}\n")
    output.insert(tk.END, f"Average Sale: {avg:.2f}\n")
    output.insert(tk.END, f"Highest Sale: {high}\n")
    output.insert(tk.END, f"Lowest Sale: {low}\n")

def generate_insights(data):
    if not data:
        return ["No data available"]

    insights = []

    avg = calculate_average(data)
    highest = findMax(data)
    lowest = findMin(data)

    # Insight 1: Overall performance
    if avg > 7000:
        insights.append("Sales are generally HIGH")
    elif avg > 4000:
        insights.append("Sales are MODERATE")
    else:
        insights.append("Sales are LOW")

    # Insight 2: Spread
    if highest - lowest > 8000:
        insights.append("Large variation in sales values")
    else:
        insights.append("Sales values are relatively stable")

    # Insight 3: Top performance
    if highest > avg * 1.5:
        insights.append("Top sales significantly outperform average")

    return insights
def show_insights():
    clearoutput()

    if not data:
        output.insert(tk.END, "⚠️ Load data first\n")
        return

    insights = generate_insights(data)

    output.insert(tk.END, " DATA INSIGHTS\n")
    output.insert(tk.END, "----------------------\n")

    for item in insights:
        output.insert(tk.END, f"- {item}\n")

def show_top():
    clearoutput()

    if not data:
        output.insert(tk.END, " Load data first\n")
        return

    top = top_values(data)

    output.insert(tk.END, " TOP 3 SALES\n")
    output.insert(tk.END, "----------------------\n")

    for i, value in enumerate(top, start=1):
        output.insert(tk.END, f"{i}. {value}\n")


title = tk.Label(
    window,
    text=" Data Insight Tool",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="#1e1e1e"
)
title.pack(pady=10)

button_frame = tk.Frame(window, bg="#1e1e1e")
button_frame.pack(pady=10)

btn_style = {
    "font": ("Arial", 10),
    "width": 15,
    "bg": "#007acc",
    "fg": "white",
    "bd": 0
}

btn_load = tk.Button(button_frame, text="Load Data", command=load, **btn_style)
btn_report = tk.Button(button_frame, text="Show Report", command=show_report, **btn_style)
btn_top = tk.Button(button_frame, text="Top Sales", command=show_top, **btn_style)
btn_chart= tk.Button(button_frame,text= "Draw Chart", command= draw_chart, **btn_style)
btn_insight= tk.Button(button_frame,text= "Insight", command= show_insights, **btn_style)

btn_load.grid(row=0, column=0, padx=5)
btn_report.grid(row=0, column=1, padx=5)
btn_top.grid(row=0, column=2, padx=5)
btn_chart.grid(row=0, column=3, padx=5)
btn_insight.grid(row=0, column=4, padx=5)


output_frame = tk.Frame(window)
output_frame.pack(pady=10)

output = tk.Text(
    output_frame,
    height=15,
    width=60,
    bg="#252526",
    fg="white",
    insertbackground="white",
    font=("Consolas", 10)
)

output.pack()

window.mainloop()
