import tkinter as tk
from tkinter import ttk

class App:
    def __init__(self,root):
        self.root=root; root.title("Plus-Minus Entry Controller"); root.geometry("650x500")
        self.value=tk.IntVar(value=10); self.step=tk.IntVar(value=1)
        ttk.Label(root,text="Plus-Minus Entry Controller",font=("Segoe UI",19,"bold")).pack(anchor="w",padx=20,pady=18)
        ttk.Label(root,text="Change the numeric value using large step buttons instead of typing.").pack(anchor="w",padx=20)
        panel=ttk.LabelFrame(root,text="Value controller",padding=24); panel.pack(fill="both",expand=True,padx=20,pady=20)
        self.display=tk.Label(panel,text="10",font=("Segoe UI",42,"bold"),fg="#1d4ed8")
        self.display.pack(pady=18)
        controls=ttk.Frame(panel); controls.pack()
        tk.Button(controls,text="−",font=("Segoe UI",25,"bold"),width=5,height=2,bg="#fee2e2",
                  command=lambda:self.change(-1)).pack(side="left",padx=14)
        tk.Button(controls,text="+",font=("Segoe UI",25,"bold"),width=5,height=2,bg="#dcfce7",
                  command=lambda:self.change(1)).pack(side="left",padx=14)
        row=ttk.Frame(panel); row.pack(pady=24)
        ttk.Label(row,text="Step size:").pack(side="left",padx=8)
        ttk.Radiobutton(row,text="1",variable=self.step,value=1).pack(side="left",padx=8)
        ttk.Radiobutton(row,text="5",variable=self.step,value=5).pack(side="left",padx=8)
        ttk.Radiobutton(row,text="10",variable=self.step,value=10).pack(side="left",padx=8)
        ttk.Button(panel,text="Reset to 10",command=self.reset).pack()
        self.status=ttk.Label(panel,text="Value range: 0–100"); self.status.pack(pady=12)
    def change(self,direction):
        self.value.set(max(0,min(100,self.value.get()+direction*self.step.get())))
        self.display.config(text=str(self.value.get()))
    def reset(self):
        self.value.set(10); self.display.config(text="10")
if __name__=="__main__":
    root=tk.Tk(); App(root); root.mainloop()
