import tkinter as tk

ventana = tk.Tk()
ventana.title("Compra de cafe o cacao")
ventana.geometry("750x450")

ventana.columnconfigure(0, weight=1)
ventana.columnconfigure(1, weight=1)
ventana.columnconfigure(2, weight=1)

ventana.config(background="#f6f6f6")
    
ventana.mainloop()