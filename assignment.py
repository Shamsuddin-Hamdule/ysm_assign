import tkinter as tk
from tkinter import filedialog, messagebox , scrolledtext
import pandas as pd
import matplotlib.pyplot as plt

df = None # Global

root = tk.Tk()
root.title("Data Analysis using Python Tkinter")
root.geometry("600x600")

def upload_file():
    global df
    filepath = filedialog.askopenfilename(
        title="Select a file",
        filetypes = (
            ("Excel files " , "*.xlsx; *.xls"),
            ("CSV Files", "*.csv") ,)
        )

    if filepath:
        try:
            if filepath.endswith(".csv"):
                df=pd.read_csv(filepath)
            else:
                df=pd.read_excel(filepath)

            label.configure(text=f"Selected file successfully : \n{filepath}\n Rows: {df.shape[0]}|Columns: {df.shape[1]}")
            update_groupbyc()
            btn_check_missing.configure(state="normal")
            btn_fill_null.configure(state="normal")
            btn_drop_null.configure(state="normal")
            btn_RD.configure(state="normal")
            btn_RC.configure(state="normal")
            btn_avg.configure(state="normal")
            btn_mm.configure(state="normal")
            btn_value_counts.config(state="normal")
            btn_bar.config(state="normal")
            btn_pie.config(state="normal")
            btn_hist.config(state="normal")
            btn_scatter.config(state="normal")
        except Exception as e:
            messagebox.showerror("Error",f"Could not Load file: \n{e}")
    else:
        label.configure(text="No file selected")

def check_missing():
    if df is not None:
        result = df.isnull().sum().to_string()
        text_box.delete(1.0, tk.END)
        text_box.insert(tk.END , "Missing Values \n")
        text_box.insert(tk.END,result)
    else:
        messagebox.showwarning("warning","Please Upload a file first")

def fn():
    global df
    if df is not None:
        df = df.fillna(0)
        text_box.delete(1.0, tk.END)
        text_box.insert(tk.END , "all Missing Values have been replaced \n")
        text_box.insert(tk.END,f"Rows: {df.shape[0]} | Columns {df.shape[1]}")
    else:
        messagebox.showwarning("warning","Please Upload a file first")

def dn():
    global df
    if df is not None:
        before = df.shape
        df = df.dropna()
        after = df.shape
        text_box.delete(1.0, tk.END)
        text_box.insert(tk.END , "all Missing Values have been Removed \n")
        text_box.insert(tk.END,f"Before Rows: {before[0]} | Columns {before[1]}\n")
        text_box.insert(tk.END,f"After Rows: {after[0]} | Columns {after[1]}")
    else:
        messagebox.showwarning("warning","Please Upload a file first")

def RD():
    global df
    if df is not None:
        before = df.shape
        df = df.drop_duplicates()
        after = df.shape
        text_box.delete(1.0, tk.END)
        text_box.insert(tk.END , "all Duplicate Values have been Removed \n")
        text_box.insert(tk.END,f"Before Rows: {before[0]} | Columns {before[1]}\n")
        text_box.insert(tk.END,f"After Rows: {after[0]} | Columns {after[1]}")
    else:
        messagebox.showwarning("warning","Please Upload a file first")
    
def RC():
    global df
    if df is not None:
        before = list(df.columns)
        df.columns = df.columns.str.strip().str.lower()
        after = list(df.columns)
        text_box.delete(1.0, tk.END)
        text_box.insert(tk.END , "Column Names reformed \n")
        text_box.insert(tk.END,f"Before {before}\n")
        text_box.insert(tk.END,f"After {after} \n")
    else:
        messagebox.showwarning("warning","Please Upload a file first")

def avg():
    if df is not None:
        number_col = df.select_dtypes(include='number').columns
        if len(number_col) ==0:
            text_box.delete(1.0, tk.END)
            text_box.insert(tk.END , "No Number columns")
        else:
            result = df[number_col].mean().to_string()
            text_box.delete(1.0, tk.END)
            text_box.insert(tk.END , "Average \n")
            text_box.insert(tk.END,f"{result}\n")
    else:
        messagebox.showwarning("warning","Please Upload a file first")

def minmax():
    if df is not None:
        number_col = df.select_dtypes(include='number').columns
        if len(number_col) ==0:
            text_box.delete(1.0, tk.END)
            text_box.insert(tk.END , "No Number columns")
        else:
            mini = df[number_col].min().to_string()
            maxi = df[number_col].max().to_string()
            
            text_box.delete(1.0, tk.END)
            text_box.insert(tk.END , "Minimum Value \n")
            text_box.insert(tk.END,f"{mini}\n")
            text_box.insert(tk.END , "Maximum Value \n")
            text_box.insert(tk.END,f"{maxi}\n")
    else:
        messagebox.showwarning("warning","Please Upload a file first")

def update_groupbyc():
    menu = dropdown_gbc["menu"]
    menu.delete(0,"end")
    for col in df.columns:
        menu.add_command(label=col, command=lambda value=col: groupbyc.set(value))
    btn_gbc.configure(state="normal")

def gbc():
    if df is not None:
        col = groupbyc.get()
        try:
            result = df.groupby(col).mean(numeric_only=True).to_string()
            text_box.delete(1.0, tk.END)
            text_box.insert(tk.END , "Grouped by {col} \n")
            text_box.insert(tk.END,f"{result}\n")
        except Exception as e:
            text_box.delete(1.0, tk.END)
            text_box.insert(tk.END , f"Error while grouping : {e} \n")
    else:
        messagebox.showwarning("warning","Please Upload a file first")

def value_counts():
    if df is not None:
        col = groupbyc.get()
        if col == "":
            messagebox.showwarning("Warning", "Please select a column for value counts")
            return
        
        try:
            result = df[col].value_counts().to_string()
            text_box.delete(1.0, tk.END)
            text_box.insert(tk.END, f" Value Counts for column '{col}':\n\n")
            text_box.insert(tk.END, result)
        except Exception as e:
            text_box.delete(1.0, tk.END)
            text_box.insert(tk.END, f" Error while calculating value counts: {e}")
    else:
        messagebox.showwarning("Warning", "Please upload a file first")

def plot_pie():
    if df is not None:
        col = groupbyc.get()
        if col == "":
            messagebox.showwarning("Warning", "Please select a column for Pie Chart")
            return
        try:
            counts = df[col].value_counts().head(10)  # Always Top 10 values
            plt.figure(figsize=(6,4))
            counts.plot(kind='pie')
            plt.title(f"Top 10 {col} values")
            plt.xlabel(col)
            plt.ylabel("Count")
            plt.tight_layout()
            plt.savefig("pie.png")
            plt.show()
        except Exception as e:
            messagebox.showerror("Error", f" Could not plot Bar Chart: {e}")
    else:
        messagebox.showwarning("Warning", "Please upload a file first")
        
def plot_bar():
    if df is not None:
        col = groupbyc.get()
        if col == "":
            messagebox.showwarning("Warning", "Please select a column for Bar Chart")
            return
        try:
            counts = df[col].value_counts().head(10)  # Always Top 10 values
            plt.figure(figsize=(6,4))
            counts.plot(kind='bar')
            plt.title(f"Top 10 {col} values")
            plt.xlabel(col)
            plt.ylabel("Count")
            plt.tight_layout()
            plt.savefig("bar.png")
            plt.show()
        except Exception as e:
            messagebox.showerror("Error", f"Could not plot Bar Chart: {e}")
    else:
        messagebox.showwarning("Warning", "Please upload a file first")

def plot_histogram():
    if df is not None:
        col = df.select_dtypes(include=["int64","float64"]).columns[0]
        df[col].plot(kind="hist", bins=10, edgecolor="black")
        plt.title(f"Histogram of {col}")
        plt.savefig("histo.png")
        plt.show()

def plot_scatter():
    if df is not None:
        nums = df.select_dtypes(include=["int64","float64"]).columns
        if len(nums) >= 2:
            x, y = nums[0], nums[1]
            plt.scatter(df[x], df[y], alpha=0.6)
            plt.xlabel(x)
            plt.ylabel(y)
            plt.title(f"Scatter: {x} vs {y}")
            plt.savefig("scatter.png")
            plt.show()
        else:
            messagebox.showwarning("Warning", "Not enough numeric columns for scatter plot")



btn = tk.Button(root, text = "Upload file" , command=upload_file,padx=10,pady=10)
btn.pack(pady=20)

label = tk.Label(root,text="No file selected", wraplength=350,justify="center")
label.pack(pady =10)

Oframe = tk.Frame()
Oframe.pack()

OLabel = tk.Label (Oframe , text = "Operations").grid(row=0,column=0)

btn_check_missing = tk.Button(Oframe , text = "Check Missing Values" , command=check_missing , state="disabled")
btn_check_missing.grid(row=1,column=0)

btn_fill_null = tk.Button(Oframe , text = "Fill null Values" , command=fn , state="disabled")
btn_fill_null.grid(row=1,column=1)

btn_drop_null = tk.Button(Oframe , text = "drop null Values" , command=dn , state="disabled")
btn_drop_null.grid(row=1,column=2)

btn_RD = tk.Button(Oframe , text = "Remove Duplicates" , command=RD , state="disabled")
btn_RD.grid(row=1,column=3)

btn_RC = tk.Button(Oframe , text = "Rename columns" , command=RC , state="disabled")
btn_RC.grid(row=1,column=4)

Aframe = tk.Frame()
Aframe.pack()

ALabel = tk.Label (Aframe , text = "Analysis").grid(row=0,column=0)

btn_avg = tk.Button(Aframe , text = "Find Avg" , command=avg , state="disabled")
btn_avg.grid(row=1,column=0)

btn_mm = tk.Button(Aframe , text = "Find Min and Max" , command=minmax , state="disabled")
btn_mm.grid(row=1,column=1)

groupbyc = tk.StringVar()
groupbyc.set("") #default empty

label_gbc = tk.Label(Aframe, text = "Select column to group by")
label_gbc.grid(row=2 , column=0)

dropdown_gbc = tk.OptionMenu(Aframe , groupbyc , ())
dropdown_gbc.grid(row=2 , column=1)

btn_gbc = tk.Button(Aframe , text = " group by Column " , command = gbc , state = "disabled")
btn_gbc.grid(row=2,column=2)

btn_value_counts = tk.Button(Aframe, text="Value Counts", command=value_counts, state="disabled")
btn_value_counts.grid(row=2, column=3, padx=5, pady=5)

Dframe = tk.Frame()
Dframe.pack()

DLabel = tk.Label (Dframe , text = "Data Visualization").grid(row=0,column=0)

btn_bar = tk.Button(Dframe, text="Bar Chart", command=plot_bar, state="disabled")
btn_bar.grid(row=1, column=0, padx=5)

btn_pie = tk.Button(Dframe, text="Pie Chart", command=plot_pie, state="disabled")
btn_pie.grid(row=1, column=1, padx=5)

btn_hist = tk.Button(Dframe, text="Histogram", command=plot_histogram, state="disabled")
btn_hist.grid(row=1, column=2, padx=5)

btn_scatter = tk.Button(Dframe, text="Scatter Plot", command=plot_scatter, state="disabled")
btn_scatter.grid(row=1, column=3, padx=5)

text_box = scrolledtext.ScrolledText(root, width=70 , height=15, wrap=tk.WORD)
text_box.pack(pady=10)

root.mainloop()
