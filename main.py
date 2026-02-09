import json
import customtkinter as ctk

DATA_FILE = "albums.json"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


def load_data():
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


class VendingMachine(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Linkin Park Vending Machine")
        self.geometry("850x450")

        self.data = load_data()
        self.money = 0.0

        self.selected_index = None
        self.checkbox_vars = []

        # Set up the main header
        ctk.CTkLabel(
            self,
            text="Linkin Park Vending Machine",
            font=ctk.CTkFont(size=20, weight="bold")
        ).pack(pady=10)

        # Container for the album list
        self.table = ctk.CTkFrame(self)
        self.table.pack(padx=10, pady=5, fill="x")

        self.draw_table()

        # Label to show the user what's happening
        self.status = ctk.CTkLabel(self, text="Select an album")
        self.status.pack(pady=5)

        # Main purchase button
        ctk.CTkButton(
            self,
            text="Buy",
            command=self.buy_album,
            width=200
        ).pack(pady=5)

        # Bottom section for handling currency
        money_frame = ctk.CTkFrame(self)
        money_frame.pack(side="bottom", fill="x", padx=10, pady=10)

        ctk.CTkButton(
            money_frame, text="+ $1",
            width=60,
            command=lambda: self.add_money(1)
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            money_frame, text="+ $5",
            width=60,
            command=lambda: self.add_money(5)
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            money_frame, text="+ $10",
            width=60,
            command=lambda: self.add_money(10)
        ).pack(side="left", padx=5)

        self.money_label = ctk.CTkLabel(
            money_frame,
            text="Money: $0.00",
            font=ctk.CTkFont(size=14, weight="bold")
        )
        self.money_label.pack(side="right", padx=10)

    # Populates the album grid
    def draw_table(self):
        headers = ["Select", "Album", "Price", "Stock"]
        for c, h in enumerate(headers):
            ctk.CTkLabel(
                self.table,
                text=h,
                font=ctk.CTkFont(weight="bold")
            ).grid(row=0, column=c, padx=10)

        for i, album in enumerate(self.data):
            var = ctk.IntVar(value=0)
            self.checkbox_vars.append(var)

            checkbox = ctk.CTkCheckBox(
                self.table,
                text="",
                variable=var,
                command=lambda idx=i: self.on_check(idx)
            )
            checkbox.grid(row=i + 1, column=0, padx=10)

            ctk.CTkLabel(
                self.table, text=album["NAME"]
            ).grid(row=i + 1, column=1, padx=10)

            ctk.CTkLabel(
                self.table, text=f"${album['COST']:.2f}"
            ).grid(row=i + 1, column=2, padx=10)

            ctk.CTkLabel(
                self.table, text=album["AMOUNT"]
            ).grid(row=i + 1, column=3, padx=10)

    # Make sure only one album is selected at a time
    def on_check(self, index):
        for i, var in enumerate(self.checkbox_vars):
            if i != index:
                var.set(0)

        self.selected_index = index
        album = self.data[index]
        self.status.configure(text=f"Selected: {album['NAME']}")

    # Update balance and UI when user inserts cash
    def add_money(self, amount):
        self.money += amount
        self.money_label.configure(text=f"Money: ${self.money:.2f}")

    # Handle the transaction logic
    def buy_album(self):
        if self.selected_index is None:
            self.status.configure(text="Select an album first")
            return

        album = self.data[self.selected_index]

        if album["AMOUNT"] <= 0:
            self.status.configure(text="Out of stock")
            return

        if self.money < album["COST"]:
            self.status.configure(text="Not enough money")
            return

        # Process the purchase
        album["AMOUNT"] -= 1
        self.money -= album["COST"]
        save_data(self.data)

        self.status.configure(text=f"Dispensed: {album['NAME']}")
        self.money_label.configure(text=f"Money: ${self.money:.2f}")

        # Rebuild the table to reflect updated stock
        for w in self.table.winfo_children():
            w.destroy()
        self.checkbox_vars.clear()
        self.draw_table()
        
        # Reset the selection state
        self.checkbox_vars[self.selected_index].set(0)
        self.selected_index = None


if __name__ == "__main__":
    app = VendingMachine()
    app.mainloop()