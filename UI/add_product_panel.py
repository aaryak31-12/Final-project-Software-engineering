from PySide6.QtWidgets import (QWidget, QVBoxLayout, QFormLayout, QLineEdit, 
                               QComboBox, QSpinBox, QHBoxLayout, QPushButton, 
                               QLabel)
from PySide6.QtCore import Signal, Qt

class AddProductPanel(QWidget):
    product_submitted = Signal(dict)
    product_edited = Signal(dict)  # Signal for edited product data
    product_deleted = Signal(str)  # Signal for deleted product ID

    def __init__(self, parent=None):
        super().__init__(parent)
        self.is_edit_mode = False  # Flag to track if the form is in edit mode

        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(5, 5, 5, 5)
        self.main_layout.setSpacing(15)
        
        self.title_label = QLabel("Add New Product")
        self.title_label.setStyleSheet("font-size: 16px; font-weight: bold; color: #333;")
        self.main_layout.addWidget(self.title_label)
        
        self.form_layout = QFormLayout()
        self.form_layout.setSpacing(12)
        self.form_layout.setLabelAlignment(Qt.AlignLeft)
        
        # Required Product ID field
        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText("e.g., SKU-101")
        
        # Required Product Name field
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("e.g., iPhone 15 Pro")
        
        self.category_input = QComboBox()
        self.category_input.addItems(["Electronics", "Apparel", "Logistics", "Office Supplies", "Food & Beverages", "Health & Personal Care", "Tools & Hardwares", "Others"])
        
        # Side-by-Side Horizontal Row for Stock and Threshold
        stock_layout = QHBoxLayout()
        stock_layout.setSpacing(8)
        
        self.qty_input = QSpinBox()
        self.qty_input.setRange(0, 99999)
        self.qty_input.setSuffix(" units")
        
        self.alert_threshold_input = QSpinBox()
        self.alert_threshold_input.setRange(0, 1000)
        self.alert_threshold_input.setValue(5)
        self.alert_threshold_input.setSuffix(" units")
        
        stock_layout.addWidget(self.qty_input, stretch=1)
        stock_layout.addWidget(self.alert_threshold_input, stretch=1)
        
        self.form_layout.addRow("Product ID *", self.id_input)
        self.form_layout.addRow("Product Name *", self.name_input)
        self.form_layout.addRow("Category", self.category_input)
        self.form_layout.addRow("Initial Qty / Alert Floor", stock_layout)
        
        self.main_layout.addLayout(self.form_layout)
        self.main_layout.addStretch()
        
        self.save_btn = QPushButton("Save Product")
        self.save_btn.setFixedHeight(36)
        self.save_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078D4; 
                color: white; 
                font-weight: bold; 
                border-radius: 4px;
            }
            QPushButton:hover { background-color: #106EBE; }
            QPushButton:pressed { background-color: #005A9E; }
        """)

        self.delete_btn = QPushButton("Remove Product")
        self.delete_btn.setFixedHeight(36)
        self.delete_btn.setStyleSheet("""
            QPushButton {
                background-color: #DC2626; 
                color: white; 
                font-weight: bold; 
                border-radius: 4px;
            }
            QPushButton:hover { background-color: #A4262C; }
            QPushButton:pressed { background-color: #8E1F24; }
        """)
        self.delete_btn.hide()  # Initially hidden; only shown in edit mode

        self.main_layout.addWidget(self.save_btn)
        self.main_layout.addWidget(self.delete_btn)
        self.save_btn.clicked.connect(self.handle_save)
        self.delete_btn.clicked.connect(self.handle_delete)

    def set_add_mode(self):
        """Switches the form to Add Product mode."""
        self.is_edit_mode = False
        self.title_label.setText("Add New Product")
        self.save_btn.setText("Save Product")
        self.id_input.setEnabled(True)
        self.delete_btn.hide()  # Hide delete button in add mode
        self.clear_form()

    def set_edit_mode(self, product_data):
        """Switches the form to Edit Product mode and populates fields with existing data."""
        self.is_edit_mode = True
        self.title_label.setText(f"Edit Product ({product_data['product_id']})")
        self.save_btn.setText("Update Product")
        self.delete_btn.show()  # Show delete button in edit mode

        self.id_input.setText(str(product_data.get("product_id", "")))
        self.id_input.setEnabled(False)  # Product ID should not be editable
        self.id_input.setStyleSheet("")
        
        # Populate fields with existing product data
        self.name_input.setText(str(product_data.get("name", "")))
        self.name_input.setStyleSheet("")

        self.category_input.setCurrentText(str(product_data.get("category", "")))
        self.qty_input.setValue(int(product_data.get("quantity", 0)))
        self.alert_threshold_input.setValue(int(product_data.get("low_stock_threshold", 5)))

    def handle_save(self):
        product_id = self.id_input.text().strip()
        product_name = self.name_input.text().strip()
        
        # Validate both required fields
        has_error = False
        if not product_id:
            self.id_input.setStyleSheet("border: 1px solid red;")
            self.id_input.setPlaceholderText("Product ID is required!")
            has_error = True
        else:
            self.id_input.setStyleSheet("")
            
        if not product_name:
            self.name_input.setStyleSheet("border: 1px solid red;")
            self.name_input.setPlaceholderText("Name is required!")
            has_error = True
        else:
            self.name_input.setStyleSheet("")    
        if has_error:
            return
        
        form_data = {
            "product_id": product_id,
            "name": product_name,
            "category": self.category_input.currentText(),
            "quantity": self.qty_input.value(),
            "low_stock_threshold": self.alert_threshold_input.value()
        }

        if self.is_edit_mode:
            self.product_edited.emit(form_data)
        else:
            self.product_submitted.emit(form_data)
            self.clear_form()
        
        #self.product_submitted.emit(form_data)
        #self.clear_form()

    def handle_delete(self):
        """Emits a signal to delete the product based on its ID."""
        product_id = self.id_input.text().strip()
        if product_id:
            self.product_deleted.emit(product_id)
        
    def clear_form(self):
        self.id_input.clear()
        self.name_input.clear()
        self.category_input.setCurrentIndex(0)
        self.qty_input.setValue(0)
        self.alert_threshold_input.setValue(5)
