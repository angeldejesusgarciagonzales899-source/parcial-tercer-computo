import json
import random
import tkinter as tk
from pathlib import Path
from tkinter import messagebox, ttk


CATALOGO = {
    "Snacks": [
        "Papas fritas",
        "Nachos con queso",
        "Palomitas de mantequilla",
        "Alitas boneless",
    ],
    "Bebidas": [
        "Refresco de cola",
        "Limonada natural",
        "Café helado",
        "Agua mineral",
    ],
    "Comida rápida": [
        "Hamburguesa clásica",
        "Hot dog especial",
        "Tacos al pastor",
        "Pizza individual",
    ],
    "Postres": [
        "Brownie con helado",
        "Donas glaseadas",
        "Pay de limón",
        "Fresas con crema",
    ],
}


class FoodFlashApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Food Flash")
        self.root.geometry("460x580")
        self.root.minsize(420, 540)
        self.root.configure(bg="#FFF8F1")

        self.orders_file = Path.home() / "FoodFlash_pedidos.json"
        self._configure_styles()
        self._build_ui()
        self._on_category_change(default_product="Papas fritas")

    def _configure_styles(self) -> None:
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TCombobox",
            fieldbackground="#FFFFFF",
            background="#FFFFFF",
            foreground="#1F2937",
            padding=6,
        )

    def _build_ui(self) -> None:
        header = tk.Frame(self.root, bg="#FF5A1F", pady=18, padx=16)
        header.pack(fill="x")

        tk.Label(
            header,
            text="FOOD FLASH",
            font=("Segoe UI", 20, "bold"),
            fg="#FFFFFF",
            bg="#FF5A1F",
        ).pack()

        tk.Label(
            header,
            text="TU ANTOJO, A UN CLIC",
            font=("Segoe UI", 10, "bold"),
            fg="#FFF3EB",
            bg="#FF5A1F",
        ).pack(pady=(3, 0))

        body = tk.Frame(self.root, bg="#FFF8F1", padx=22, pady=18)
        body.pack(fill="both", expand=True)

        # Nombre del cliente
        tk.Label(
            body,
            text="Nombre del cliente",
            font=("Segoe UI", 10, "bold"),
            fg="#1F2937",
            bg="#FFF8F1",
        ).pack(anchor="w")

        self.name_var = tk.StringVar()
        name_entry = tk.Entry(
            body,
            textvariable=self.name_var,
            font=("Segoe UI", 10),
            bg="#FFFFFF",
            fg="#1F2937",
            relief="solid",
            bd=1,
        )
        name_entry.pack(fill="x", pady=(5, 14), ipady=6)
        name_entry.insert(0, "")
        self._add_placeholder(name_entry, self.name_var, "Escribe tu nombre...")

        # Categoría: ¿Qué deseas comprar?
        tk.Label(
            body,
            text="¿Qué deseas comprar?",
            font=("Segoe UI", 10, "bold"),
            fg="#1F2937",
            bg="#FFF8F1",
        ).pack(anchor="w")

        self.category_var = tk.StringVar(value="Snacks")
        self.category_combo = ttk.Combobox(
            body,
            textvariable=self.category_var,
            values=list(CATALOGO.keys()),
            state="readonly",
            font=("Segoe UI", 10),
        )
        self.category_combo.pack(fill="x", pady=(5, 14))
        self.category_combo.bind("<<ComboboxSelected>>", lambda _e: self._on_category_change())

        # Producto
        tk.Label(
            body,
            text="Producto",
            font=("Segoe UI", 10, "bold"),
            fg="#1F2937",
            bg="#FFF8F1",
        ).pack(anchor="w")

        self.product_var = tk.StringVar(value="Papas fritas")
        self.product_combo = ttk.Combobox(
            body,
            textvariable=self.product_var,
            values=CATALOGO["Snacks"],
            state="readonly",
            font=("Segoe UI", 10),
        )
        self.product_combo.pack(fill="x", pady=(5, 14))

        # Comentarios
        tk.Label(
            body,
            text="Comentarios",
            font=("Segoe UI", 10, "bold"),
            fg="#1F2937",
            bg="#FFF8F1",
        ).pack(anchor="w")

        self.comments_text = tk.Text(
            body,
            height=4,
            font=("Segoe UI", 10),
            bg="#FFFFFF",
            fg="#1F2937",
            relief="solid",
            bd=1,
            wrap="word",
        )
        self.comments_text.pack(fill="x", pady=(5, 18))
        self._add_text_placeholder(self.comments_text, "¿Alguna indicación para tu pedido?")

        # Botones REALIZAR PEDIDO y LIMPIAR
        buttons_frame = tk.Frame(body, bg="#FFF8F1")
        buttons_frame.pack(fill="x")

        tk.Button(
            buttons_frame,
            text="REALIZAR PEDIDO",
            font=("Segoe UI", 10, "bold"),
            bg="#FF5A1F",
            fg="#FFFFFF",
            activebackground="#E24810",
            activeforeground="#FFFFFF",
            relief="flat",
            cursor="hand2",
            pady=10,
            command=self._submit_order,
        ).pack(side="left", fill="x", expand=True, padx=(0, 8))

        tk.Button(
            buttons_frame,
            text="LIMPIAR",
            font=("Segoe UI", 10, "bold"),
            bg="#E5E7EB",
            fg="#1F2937",
            activebackground="#D1D5DB",
            activeforeground="#1F2937",
            relief="flat",
            cursor="hand2",
            pady=10,
            command=self._clear_form,
        ).pack(side="right", padx=(4, 0), ipadx=12)

    def _add_placeholder(self, entry: tk.Entry, var: tk.StringVar, placeholder: str) -> None:
        entry._placeholder = placeholder
        entry._is_placeholder = True
        var.set(placeholder)
        entry.configure(fg="#9CA3AF")

        def on_focus_in(_event: tk.Event) -> None:
            if entry._is_placeholder:
                var.set("")
                entry.configure(fg="#1F2937")
                entry._is_placeholder = False

        def on_focus_out(_event: tk.Event) -> None:
            if not var.get().strip():
                var.set(placeholder)
                entry.configure(fg="#9CA3AF")
                entry._is_placeholder = True

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)

    def _add_text_placeholder(self, widget: tk.Text, placeholder: str) -> None:
        widget._placeholder = placeholder
        widget._is_placeholder = True
        widget.insert("1.0", placeholder)
        widget.configure(fg="#9CA3AF")

        def on_focus_in(_event: tk.Event) -> None:
            if widget._is_placeholder:
                widget.delete("1.0", "end")
                widget.configure(fg="#1F2937")
                widget._is_placeholder = False

        def on_focus_out(_event: tk.Event) -> None:
            if not widget.get("1.0", "end").strip():
                widget.delete("1.0", "end")
                widget.insert("1.0", placeholder)
                widget.configure(fg="#9CA3AF")
                widget._is_placeholder = True

        widget.bind("<FocusIn>", on_focus_in)
        widget.bind("<FocusOut>", on_focus_out)

    def _get_customer_name(self) -> str:
        name_entry = self.root.nametowidget(
            [w for w in self.root.winfo_children() if isinstance(w, tk.Frame)][1]
            .winfo_children()[1]
            ._w
        )
        if getattr(name_entry, "_is_placeholder", False):
            return ""
        return self.name_var.get().strip()

    def _get_comments(self) -> str:
        if getattr(self.comments_text, "_is_placeholder", False):
            return ""
        return self.comments_text.get("1.0", "end").strip()

    def _on_category_change(self, default_product: str | None = None) -> None:
        category = self.category_var.get()
        products = CATALOGO.get(category, [])
        self.product_combo.configure(values=products)
        if default_product and default_product in products:
            self.product_var.set(default_product)
        elif products:
            self.product_var.set(products[0])
        else:
            self.product_var.set("")

    def _save_order(self, order: dict) -> None:
        existing = []
        if self.orders_file.exists():
            try:
                existing = json.loads(self.orders_file.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                existing = []
        existing.append(order)
        self.orders_file.write_text(
            json.dumps(existing, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )

    def _submit_order(self) -> None:
        customer = self._get_customer_name()
        if not customer:
            messagebox.showwarning("Campo requerido", "Por favor, escribe tu nombre.")
            return

        order = {
            "folio": f"FF-{random.randint(1000, 9999)}",
            "cliente": customer,
            "categoria": self.category_var.get(),
            "producto": self.product_var.get(),
            "comentarios": self._get_comments() or "Sin indicaciones adicionales",
        }
        self._save_order(order)

        messagebox.showinfo(
            "Pedido realizado",
            f"Folio: {order['folio']}\n"
            f"Cliente: {order['cliente']}\n"
            f"Categoría: {order['categoria']}\n"
            f"Producto: {order['producto']}\n"
            f"Comentarios: {order['comentarios']}",
        )

    def _clear_form(self) -> None:
        name_entry = self.root.nametowidget(
            [w for w in self.root.winfo_children() if isinstance(w, tk.Frame)][1]
            .winfo_children()[1]
            ._w
        )
        self._add_placeholder(name_entry, self.name_var, "Escribe tu nombre...")
        self.category_var.set("Snacks")
        self._on_category_change(default_product="Papas fritas")

        self.comments_text.configure(state="normal")
        self._add_text_placeholder(self.comments_text, "¿Alguna indicación para tu pedido?")
        self.root.focus_set()


def main() -> None:
    root = tk.Tk()
    FoodFlashApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()