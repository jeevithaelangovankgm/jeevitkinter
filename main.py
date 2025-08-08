import tkinter
from docxtpl import DocxTemplate

doc = DocxTemplate("invoice_template.docx")

invoice_list = [[2, "pen", 0.5, 1],
                [1, "paper pack", 5, 5],
                [2, "notebook", 2, 4]]


doc.render({"name":"john", 
            "phone":"555-55555",
            "invoice_list": invoice_list,
            "subtotal":10,
            "salestax":"10%",
            "total":9})
doc.save("new_invoice.docx")



from tkinter import ttk
from docxtpl import DocxTemplate
docxtpl = DocxTemplate("invoice_template.docx")
invoice_list = [[2, "pen", 0.5, 1],
                [1, "paper pack", 5, 5],
                [2, "notebook", 2, 4]]
doc.render({"name":"john", 
            "phone":"555-55555",
            "invoice_list": invoice_list,
            "subtotal":10,
            "salestax":"10%",
            "total":9})
doc.save("new_invoice.docx")
import datetime
from tkinter import messagebox
# Clear input fields for item entry
def clear_item():
    qty_spinbox.delete(0, tkinter.END)
    qty_spinbox.insert(0, "1")
    desc_entry.delete(0, tkinter.END)
    price_spinbox.delete(0, tkinter.END)
    price_spinbox.insert(0, "0.0")

# Global invoice list to hold all added items
invoice_list = []

# Add item to Treeview and internal list
def add_item():
    try:
        qty = int(qty_spinbox.get())
        desc = desc_entry.get()
        price = float(price_spinbox.get())
        if not desc:
            messagebox.showerror("Input Error", "Description cannot be empty.")
            return
        line_total = qty * price
        invoice_item = [qty, desc, price, line_total]
        tree.insert('', 0, values=invoice_item)
        invoice_list.append(invoice_item)
        clear_item()
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid quantity and price.")

# Reset all fields and clear items
def new_invoice():
    first_name_entry.delete(0, tkinter.END)
    last_name_entry.delete(0, tkinter.END)
    phone_entry.delete(0, tkinter.END)
    clear_item()
    tree.delete(*tree.get_children())
    invoice_list.clear()

# Generate the Word invoice
def generate_invoice():
    if not invoice_list:
        messagebox.showerror("No Items", "Please add at least one item.")
        return

    name = first_name_entry.get() + " " + last_name_entry.get()
    phone = phone_entry.get()

    if not name.strip() or not phone.strip():
        messagebox.showerror("Input Error", "Customer name and phone number are required.")
        return

    try:
        doc = DocxTemplate("invoice_template.docx")
    except FileNotFoundError:
        messagebox.showerror("Template Missing", "invoice_template.docx not found!")
        return

    subtotal = sum(item[3] for item in invoice_list)
    salestax = 0.1  # 10%
    total = subtotal * (1 + salestax)

    doc.render({
        "name": name,
        "phone": phone,
        "invoice_list": invoice_list,
        "subtotal": "{:.2f}".format(subtotal),
        "salestax": f"{salestax * 100:.0f}%",
        "total": "{:.2f}".format(total)
    })

    filename = f"new_invoice_{name.replace(' ', '_')}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.docx"
    doc.save(filename)
    messagebox.showinfo("Invoice Saved", f"Invoice saved as {filename}")
    new_invoice()

# --- GUI Setup ---
window = tkinter.Tk()
window.title("Invoice Generator Form")

frame = tkinter.Frame(window)
frame.pack(padx=20, pady=10)

# Customer details
tkinter.Label(frame, text="First Name").grid(row=0, column=0)
tkinter.Label(frame, text="Last Name").grid(row=0, column=1)
tkinter.Label(frame, text="Phone").grid(row=0, column=2)

first_name_entry = tkinter.Entry(frame)
last_name_entry = tkinter.Entry(frame)
phone_entry = tkinter.Entry(frame)

first_name_entry.grid(row=1, column=0)
last_name_entry.grid(row=1, column=1)
phone_entry.grid(row=1, column=2)

# Item entry
tkinter.Label(frame, text="Qty").grid(row=2, column=0)
tkinter.Label(frame, text="Description").grid(row=2, column=1)
tkinter.Label(frame, text="Unit Price").grid(row=2, column=2)

qty_spinbox = tkinter.Spinbox(frame, from_=1, to=100)
desc_entry = tkinter.Entry(frame)
price_spinbox = tkinter.Spinbox(frame, from_=0.0, to=500.0, increment=0.5)
+
qty_spinbox.grid(row=3, column=0)
desc_entry.grid(row=3, column=1)
price_spinbox.grid(row=3, column=2)

tkinter.Button(frame, text="Add Item", command=add_item).grid(row=4, column=2, pady=5)

# Treeview to display items
columns = ('qty', 'desc', 'price', 'total')
tree = ttk.Treeview(frame, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col.title())
tree.grid(row=5, column=0, columnspan=3, padx=20, pady=10)

# Buttons
tkinter.Button(frame, text="Generate Invoice", command=generate_invoice).grid(row=6, column=0, columnspan=3, sticky="news", padx=20, pady=5)
tkinter.Button(frame, text="New Invoice", command=new_invoice).grid(row=7, column=0, columnspan=3, sticky="news", padx=20, pady=5)

window.mainloop()
