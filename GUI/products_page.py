from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QTableWidget, QTableWidgetItem,
    QLineEdit, QLabel
)

from Infrastructure.product_repository import ProductRepository


class ProductsPage(QWidget):

    def __init__(self):
        super().__init__()

        self.repo = ProductRepository()
        self.selected_id = None

        # -------------------------
        # MAIN LAYOUT
        # -------------------------
        layout = QVBoxLayout()

        # =========================
        # 🟦 FORM SECTION (CREATE / UPDATE INPUT)
        # =========================
        form_layout = QHBoxLayout()

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Product name")

        self.qty_input = QLineEdit()
        self.qty_input.setPlaceholderText("Quantity")

        self.add_btn = QPushButton("Add Product")
        self.add_btn.clicked.connect(self.add_product)

        form_layout.addWidget(QLabel("Name:"))
        form_layout.addWidget(self.name_input)
        form_layout.addWidget(QLabel("Qty:"))
        form_layout.addWidget(self.qty_input)
        form_layout.addWidget(self.add_btn)

        layout.addLayout(form_layout)

        # =========================
        # 🟨 ACTION BUTTONS
        # =========================
        action_layout = QHBoxLayout()

        self.update_btn = QPushButton("Update Selected")
        self.delete_btn = QPushButton("Delete Selected")

        self.update_btn.clicked.connect(self.update_product)
        self.delete_btn.clicked.connect(self.delete_product)

        action_layout.addWidget(self.update_btn)
        action_layout.addWidget(self.delete_btn)

        layout.addLayout(action_layout)

        # =========================
        # 🟩 TABLE SECTION (READ)
        # =========================
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["ID", "Name", "Quantity"])

        self.table.itemSelectionChanged.connect(self.get_selected_row)

        layout.addWidget(self.table)

        self.setLayout(layout)

        # Load initial data
        self.load_data()

    # =========================
    # ➕ CREATE
    # =========================
    def add_product(self):
        name = self.name_input.text()
        qty = self.qty_input.text()

        if not name or not qty:
            return

        try:
            qty = int(qty)
        except:
            return

        self.repo.insert(name, qty)

        self.name_input.clear()
        self.qty_input.clear()

        self.load_data()

    # =========================
    # 📥 READ (LOAD TABLE)
    # =========================
    def load_data(self):
        products = self.repo.get_all()

        self.table.setRowCount(len(products))

        for row_index, row_data in enumerate(products):
            self.table.setItem(row_index, 0, QTableWidgetItem(str(row_data[0])))
            self.table.setItem(row_index, 1, QTableWidgetItem(row_data[1]))
            self.table.setItem(row_index, 2, QTableWidgetItem(str(row_data[2])))

    # =========================
    # 🖱️ SELECT ROW
    # =========================
    def get_selected_row(self):
        row = self.table.currentRow()

        if row >= 0:
            self.selected_id = int(self.table.item(row, 0).text())
            self.name_input.setText(self.table.item(row, 1).text())
            self.qty_input.setText(self.table.item(row, 2).text())

    # =========================
    # ✏️ UPDATE
    # =========================
    def update_product(self):
        if not self.selected_id:
            return

        name = self.name_input.text()

        try:
            qty = int(self.qty_input.text())
        except:
            return

        self.repo.update(self.selected_id, name, qty)

        self.load_data()

    # =========================
    # ❌ DELETE
    # =========================
    def delete_product(self):
        if not self.selected_id:
            return

        self.repo.delete(self.selected_id)

        self.selected_id = None
        self.name_input.clear()
        self.qty_input.clear()

        self.load_data()