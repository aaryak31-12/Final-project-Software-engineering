# text menu to test the backend before the PySide6 is ready
from itertools import product
import sys
from PySide6.QtWidgets import QApplication, QMessageBox, QSpinBox, QWidget, QHBoxLayout, QPushButton, QStyle
from PySide6.QtGui import QStandardItemModel, QStandardItem, QColor
from PySide6.QtCore import Qt
from UI.IMS import MainWindow
from inventory_backend import InventoryManager


class InventoryApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.window = MainWindow()
        self.inventory = InventoryManager()

        self.table_model = QStandardItemModel()
        self.table_model.setHorizontalHeaderLabels([
            "Product Name / ID", "Category", "Quantity", "Low Stock Threshold", "Status"
        ])
        self.window.table_view.setModel(self.table_model)

        self.window.table_view.verticalHeader().setDefaultSectionSize(48)

        self.connect_signals()
        self.refresh_table()

    def connect_signals(self):
        self.window.add_product_form.product_submitted.connect(self.handle_add_product)
        self.window.edit_product_btn.clicked.connect(self.open_edit_drawer)
        self.window.add_product_form.product_edited.connect(self.handle_edit_product)
        self.window.search_input.textChanged.connect(self.refresh_table)
        self.window.category_filter.currentTextChanged.connect(self.refresh_table)
        self.window.add_product_form.product_deleted.connect(self.handle_delete_product)

        # Enable / Disable the Edit Product button based on selection
        self.window.table_view.selectionModel().selectionChanged.connect(self.on_selection_changed)

    def on_selection_changed(self):
        has_selection = self.window.table_view.selectionModel().hasSelection()
        self.window.edit_product_btn.setEnabled(has_selection)

    def open_edit_drawer(self):
        indexes = self.window.table_view.selectionModel().selectedRows()
        if not indexes:
            return  # No selection, do nothing

        # get full product data from the selected row
        row_index = indexes[0].row()
        product_data = self.table_model.item(row_index, 0).data(Qt.UserRole)  # First column

        # Load data
        self.window.add_product_form.set_edit_mode(product_data)
        self.window.side_drawer.show()
        self.window.add_product_btn.setChecked(True)
        self.window.add_product_btn.setText("Close Drawer")


    def handle_add_product(self, form_data):
        try:
            self.inventory.add_product(
                form_data["product_id"],
                form_data["name"],
                form_data["category"],
                form_data["quantity"],
                form_data["low_stock_threshold"]
            )
            self.refresh_table()
        except ValueError as error:
            QMessageBox.warning(self.window, "Invalid Input", str(error))

    def handle_edit_product(self, form_data):
        try:
            self.inventory.edit_product(
                form_data["product_id"],
                form_data["name"],
                form_data["category"],
                form_data["quantity"],
                form_data["low_stock_threshold"]
            )
            self.window.side_drawer.hide()
            self.window.add_product_btn.setChecked(False)
            self.window.add_product_btn.setText("+ Add Product")
            self.refresh_table()
        except ValueError as error:
            QMessageBox.warning(self.window, "Edit Error", str(error))

    def create_quantity_spinbox(self, product):
        spinbox = QSpinBox()
        spinbox.setRange(0, 99999)
        spinbox.setValue(int(product["quantity"]))
        spinbox.setFixedHeight(30)
        spinbox.setMinimumWidth(85)

        product_id = product["product_id"]
        current_val = int(product["quantity"])

        # Save button beside the quantity
        save_btn = QPushButton()
        save_btn.setIcon(save_btn.style().standardIcon(QStyle.SP_DialogSaveButton))
        save_btn.setFixedSize(30, 30)
        save_btn.setToolTip("Save quantity")
        save_btn.setEnabled(False)

        # Enable the save button when the quantity changes
        def on_quantity_changed(new_val):
            save_btn.setEnabled(new_val != current_val)

        # Save the quantity after confirmation
        def save_quantity():
            new_val = spinbox.value()
            diff = new_val - current_val

            if diff == 0:
                return

            reply = QMessageBox.question(
                self.window,
                "Confirm Quantity Change",
                f"Are you sure you want to change the quantity of '{product['name']}' from {current_val} to {new_val}?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )

            if reply == QMessageBox.Yes:
                try:
                    if diff > 0:
                        self.inventory.increase_stock(product_id, diff)
                    else:
                        self.inventory.decrease_stock(product_id, abs(diff))

                    self.refresh_table()

                except ValueError as error:
                    QMessageBox.warning(self.window, "Stock Update Error", str(error))
                    self.refresh_table()
            else:
                spinbox.setValue(current_val)

        spinbox.valueChanged.connect(on_quantity_changed)
        save_btn.clicked.connect(save_quantity)

        # Place the quantity and save button side by side
        quantity_widget = QWidget()
        quantity_layout = QHBoxLayout(quantity_widget)
        quantity_layout.setContentsMargins(0, 0, 0, 0)
        quantity_layout.setSpacing(4)

        quantity_layout.addWidget(spinbox, stretch=1)
        quantity_layout.addWidget(save_btn)

        return quantity_widget

    def handle_search(self, text):
        text = text.strip()
        if text:
            products = self.inventory.search_products(text)
        else:
            products = self.inventory.get_all_products()
        self.populate_table(products)

    def handle_filter(self, _=None):
        category = str(self.window.category_filter.currentText()).strip()

        if category == "All Categories":
            products = self.inventory.get_all_products()
        else:
            products = self.inventory.filter_products(category)
        self.populate_table(products)


    def refresh_dashboard(self):
        # Get the overall inventory statistics
        stats = self.inventory.get_dashboard_stats()

        self.window.total_products_label.setText(
            f"Total Products: {stats['total_products']}"
        )

        self.window.total_quantity_label.setText(
            f"Total Inventory Quantity: {stats['total_inventory_quantity']}"
        )

        self.window.low_stock_label.setText(
            f"Low Stock Products: {stats['low_stock_products']}"
        )

    def refresh_table(self):
        search_text = self.window.search_input.text().strip()
        selected_category = str(self.window.category_filter.currentText()).strip()

        category_filter = None if selected_category in ("All Categories", "") else selected_category
        products = self.inventory.list_products(
            search = search_text,
            category = category_filter
        )
        self.populate_table(products)
        self.refresh_dashboard()

    def populate_table(self, products):
        self.table_model.removeRows(0, self.table_model.rowCount())
        for row_idx, product in enumerate(products):
            # Name and product ID in one cell
            name_id_text = f"{product['name']}\nID: {product['product_id']}"
            name_id_item = QStandardItem(name_id_text)
            name_id_item.setData(product, Qt.UserRole)  # Store the full product data for later use

            category_item = QStandardItem(product["category"])
            qty_item = QStandardItem("") #qty_item = QStandardItem(str(product["quantity"]))
            threshold_item = QStandardItem(str(product["low_stock_threshold"]))
            status_item = QStandardItem(product["status"])

            #Highlight low stock products in red
            status_lower = product["status"].lower()
            if "out" in status_lower:
                status_item.setForeground(QColor("red"))
            elif "low" in status_lower:
                status_item.setForeground(QColor("orange"))
            else:
                status_item.setForeground(QColor("#16A34A"))

            row = [name_id_item, category_item, qty_item, threshold_item, status_item]
            for item in row:
                item.setEditable(False)  # Make cells non-editable
            self.table_model.appendRow(row)

            # Add a QSpinBox for the quantity column
            qty_index = self.table_model.index(row_idx, 2)
            qty_spinbox = self.create_quantity_spinbox(product)
            self.window.table_view.setIndexWidget(qty_index, qty_spinbox)

    def handle_delete_product(self, product_id):
        product_name = self.window.add_product_form.name_input.text().strip()

        reply = QMessageBox.question(
            self.window,
            "Confirm Deletion",
            f"Are you sure you want to delete the product '{product_name}' (ID: {product_id})?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            try:
                self.inventory.remove_product(product_id)
                self.window.side_drawer.hide()
                self.window.add_product_btn.setChecked(False)
                self.window.add_product_btn.setText("+ Add Product")
                self.refresh_table()
                QMessageBox.information(self.window, "Product Removed", f"Product '{product_name}' has been removed.")
            except ValueError as error:
                QMessageBox.warning(self.window, "Remove Error", str(error))

    def run(self):
        self.window.show()
        sys.exit(self.app.exec())


"""
def show_products(products):
    if len(products) == 0:
        print("No products found.")
        return

    for product in products:
        print(
            product["product_id"], "|", product["name"], "|",
            product["category"], "| Quantity:", product["quantity"],
            "| Threshold:", product["low_stock_threshold"],
            "|", product["status"]
        )


def main():
    inventory = InventoryManager()

    while True:
        print("\n=== INVENTORY MANAGEMENT SYSTEM ===")
        print("1. Add product")
        print("2. View all products")
        print("3. Edit product")
        print("4. Remove product")
        print("5. Increase stock")
        print("6. Decrease stock")
        print("7. Search products")
        print("8. Filter by category")
        print("9. Show low-stock products")
        print("10. Show dashboard")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        # Catch invalid input or inventory errors without ending the program.
        try:
            if choice == "1":
                product_id = input("Product ID: ")
                name = input("Product name: ")
                category = input("Category: ")
                quantity = input("Quantity: ")
                threshold = input("Low-stock threshold: ")
                inventory.add_product(product_id, name, category, quantity, threshold)
                print("Product added successfully.")

            elif choice == "2":
                show_products(inventory.get_all_products())

            elif choice == "3":
                product_id = input("ID of product to edit: ")
                # Blank text means keep the current value.
                name = input("New name (Enter to keep): ")
                category = input("New category (Enter to keep): ")
                quantity = input("New quantity (Enter to keep): ")
                threshold = input("New threshold (Enter to keep): ")

                if name == "":
                    name = None
                if category == "":
                    category = None
                if quantity == "":
                    quantity = None
                if threshold == "":
                    threshold = None

                inventory.edit_product(product_id, name, category, quantity, threshold)
                print("Product updated successfully.")

            elif choice == "4":
                product_id = input("Product ID to remove: ")
                confirm = input("Type YES to confirm deletion: ")
                if confirm == "YES":
                    inventory.remove_product(product_id)
                    print("Product removed successfully.")
                else:
                    print("Deletion cancelled.")

            elif choice == "5":
                product_id = input("Product ID: ")
                amount = input("Amount received: ")
                inventory.increase_stock(product_id, amount)
                print("Stock increased successfully.")

            elif choice == "6":
                product_id = input("Product ID: ")
                amount = input("Amount sold or discarded: ")
                inventory.decrease_stock(product_id, amount)
                print("Stock decreased successfully.")

            elif choice == "7":
                search = input("Search by product name or ID: ")
                show_products(inventory.search_products(search))

            elif choice == "8":
                category = input("Category (blank for all): ")
                show_products(inventory.filter_products(category))

            elif choice == "9":
                show_products(inventory.get_low_stock_products())

            elif choice == "10":
                stats = inventory.get_dashboard_stats()
                print("Total products:", stats["total_products"])
                print("Total inventory quantity:", stats["total_inventory_quantity"])
                print("Low-stock products:", stats["low_stock_products"])

            else:
                print("Please choose one of the menu options.")

        except ValueError as error:
            print("Error:", error)
"""


if __name__ == "__main__":
    gui = InventoryApp()
    gui.run()