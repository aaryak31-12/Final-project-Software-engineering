# Inventory Management System

A desktop inventory tracking application built with **Python 3**, **PySide6**, and **SQLite**. Designed with a clean separation between the frontend GUI and backend database logic, allowing users to add, edit, remove, filter, and adjust product stock.

The application is designed for small businesses and users who want a simple and easy-to-use inventory management system without requiring an internet connection or advanced technical knowledge.

---

## Quick Start (Windows Executable)

The application can be launched directly without installing Python or any additional dependencies.

1. Open the project's GitHub repository.
2. Click **Code > Download ZIP**.
3. Extract the downloaded ZIP file.
4. Open the `exe` folder.
5. Double-click `InventoryManager.exe` to launch the application.

The inventory database is stored in the same folder as the executable. If no database exists, the application automatically creates one.

Make sure the executable is located in a folder where the user has permission to save files.

---

## Prerequisites

Before installing or running the application from source, ensure your system meets the following requirements:

* **Operating System:** Windows 10/11
* **Python:** Python 3.10 or higher (tested on Python 3.14)
* **Package Manager:** `pip` (included with standard Python installations)
* **Dependencies:**
  * `PySide6` (Qt for Python GUI framework)
  * `sqlite3` (included in Python's standard library)

These prerequisites are only required when running or building the application from source code.

---

## Installation & Configuration

### 1. Install Python 3.14 (Windows)

1. Download the **Python 3.14 Windows installer (64-bit)** from [python.org/downloads](https://www.python.org/downloads/).
2. Run the installer and check the box for **Add python.exe to PATH** if available.
3. Open PowerShell or Command Prompt and verify the installation:

   ```powershell
   python --version
   pip --version
   ```

> **Alternative (MSYS2 UCRT64 Users Only):** If you are using MSYS2 instead of standard Windows Python, open the **MSYS2 UCRT64** terminal and install Python and PySide6 via `pacman`:
>
> ```bash
> pacman -S mingw-w64-ucrt-x86_64-python mingw-w64-ucrt-x86_64-pyside6
> ```

### 2. Download the Repository & Install PySide6

1. Open the project's GitHub repository.
2. Click **Code > Download ZIP**.
3. Extract the downloaded ZIP file.
4. Open PowerShell or Command Prompt inside the extracted project folder.
5. Install the required dependencies:

   ```powershell
   python -m pip install PySide6
   ```

### 3. Database Configuration

No manual database setup is required. On first launch, `database.py` automatically creates and initializes `inventory.db` if the database does not already exist.

When running from source code, the database is stored in the project directory.

When running the executable, the database is stored in the same folder as `InventoryManager.exe`.

---

## Build Instructions

The application can be packaged into a standalone Windows executable using PyInstaller.

1. Open a terminal inside the project directory.

2. Install PyInstaller:

   ```powershell
   python -m pip install pyinstaller
   ```

3. Build the executable:

   ```powershell
   python -m PyInstaller --onefile --windowed --name InventoryManager main.py
   ```

4. The executable will be generated inside the `dist` folder.

5. Copy `InventoryManager.exe` into the `exe` folder for distribution.

6. To include existing inventory data, copy the sample `inventory.db` file into the same folder as the executable.

---

## Execution Instructions

### Running from Source Code

Open a terminal inside the project directory and run:

```powershell
python main.py
```

### Running from the Executable

1. Open the `exe` folder.
2. Double-click `InventoryManager.exe`.

No Python installation or additional dependencies are required when running the executable.

---

## Project Structure

| File / Folder | Description |
|---|---|
| `main.py` | Connects the GUI to the backend and handles user interactions. |
| `inventory_backend.py` | Handles inventory operations, search, filtering, and dashboard calculations. |
| `product.py` | Handles input validation and determines product stock status. |
| `database.py` | Creates and manages connections to the SQLite database. |
| `UI/IMS.py` | Defines the main application interface. |
| `UI/add_product_panel.py` | Handles the Add Product and Edit Product forms. |
| `inventory.db` | Stores inventory data locally. |
| `exe/` | Contains the standalone Windows executable. |
| `README.md` | Provides installation, build, execution, and testing instructions. |

The application follows a three-layer architecture consisting of the UI layer, business logic layer, and database layer. Separating these components makes the application easier to maintain, test, and debug.

---

## Core Features

* Add, edit, and remove products.
* Assign unique Product IDs.
* Prevent duplicate Product IDs.
* Increase and decrease product quantities.
* Prevent negative inventory quantities.
* Save quantity changes through a confirmation dialog.
* Search products by name or Product ID.
* Filter products by category.
* Display color-coded stock statuses:
  * **In Stock** - Green
  * **Low Stock** - Orange
  * **Out of Stock** - Red
* Display dashboard statistics:
  * Total number of products.
  * Total inventory quantity.
  * Number of low-stock products.
* Save inventory data permanently using SQLite.

Products with zero quantity are also included in the low-stock dashboard count.

---

## Testing Instructions

Launch the application using the executable or by running `python main.py`.

The following test scenarios can be used to manually verify the core functionality of the application.

| Test Scenario | Expected Result |
|---|---|
| Add a valid product | Product appears in the inventory table. |
| Add a duplicate Product ID | An error message is displayed. |
| Leave a required field empty | Product is not saved. |
| Enter a negative quantity | Invalid input is prevented. |
| Edit product information | Updated information is saved. |
| Attempt to edit a Product ID | Product ID remains unchanged. |
| Increase or decrease quantity without saving | Database remains unchanged. |
| Click the quantity Save button | A confirmation dialog appears. |
| Cancel a quantity change | Original quantity is restored. |
| Confirm a quantity change | Updated quantity is saved. |
| Reduce quantity to the low-stock threshold | Status displays Low Stock. |
| Reduce quantity to zero and save | Status displays Out of Stock. |
| Remove a product with a positive quantity | Product removal is prevented. |
| Remove a product with zero quantity | Product is removed after confirmation. |
| Search by product name or ID | Matching products are displayed. |
| Filter by category | Products in the selected category are displayed. |
| Add, remove, or update inventory | Dashboard statistics update accordingly. |
| Restart the application | Previously saved inventory data is preserved. |

The testing strategy includes unit testing, integration testing, system testing, boundary testing, persistence testing, and regression testing.

Refer to the separate Testing Package for detailed test cases, execution results, requirements traceability, and defect information.

---

## Sample Data

A sample SQLite database containing 50 products is provided for demonstration and testing purposes.

The sample data contains fictional inventory information and does not contain passwords, confidential customer information, or other private information.

To start with an empty inventory:

1. Close the application.
2. Move the existing `inventory.db` file to a backup location.
3. Launch the application again.
4. A new empty database will automatically be created.

The database used by the executable is separate from the database used when running from source code.

---

## Sample Use Walkthrough

### 1. Launch the Application

Run `python main.py` or double-click `InventoryManager.exe` inside the `exe` folder to open the main inventory table.

### 2. Add an Item

* Click **+ Add Product** in the top-right corner.
* Enter the following sample information:
  * **Product ID:** `EL-001`
  * **Product Name:** `Wireless Mouse`
  * **Category:** `Electronics`
  * **Initial Qty:** `15`
  * **Alert Floor:** `5`
* Click **Save Product**.
* The table displays Wireless Mouse (`ID: EL-001`) with a green **In Stock** status.

If the Product ID already exists, use a different unique ID.

### 3. Adjust Stock Quickly

* Click the down arrow on the Wireless Mouse quantity spinbox in the main table to reduce the quantity to `5`.
* Click the Save icon beside the quantity field.
* Select **Yes** in the confirmation dialog.
* The status switches to **Low Stock** in orange, and the change is saved to `inventory.db`.
* The dashboard statistics update accordingly.

Quantity changes are not saved until the user clicks the Save icon and confirms the change.

### 4. Search & Filter

* Select `Electronics` in the category dropdown.
* Type `Mouse` in the search bar to display matching items.

### 5. Edit a Product

* Select the Wireless Mouse row.
* Click **Edit Product**.
* Update the product name, category, quantity, or low-stock threshold.
* Click **Update Product** to save the changes.

### 6. Remove a Product

* Reduce the product quantity to `0`.
* Click the Save icon and confirm the quantity change.
* Select the product and click **Edit Product**.
* Click **Remove Product** and confirm **Yes**.

Products can only be removed when their quantity is zero.

### 7. Verify Data Persistence

* Add a product or update an existing product.
* Save the changes.
* Close and reopen the application.
* Verify that the saved product information remains available.

---

## Known Limitations

* **Fixed Product Categories:** Categories are currently predefined in the UI dropdown and cannot be dynamically added or renamed from within the interface.

* **Non-Editable Product IDs:** Once a product is created, its Product ID is locked during editing to preserve database integrity. Changing a Product ID requires removing the item after reducing its quantity to zero and recreating it.

* **Product ID is Not Generated Automatically:** Product IDs must be entered manually.

* **No Pricing or Financial Tracking:** The system tracks product names, IDs, categories, stock quantities, and low-stock thresholds, but does not store unit prices, total inventory valuation, or sales revenue.

* **No Audit History or User Accounts:** There is no login or authentication system or transaction log tracking who added, edited, or adjusted stock quantities and when those changes occurred.

* **Local Desktop Application:** The application runs locally and does not support cloud synchronization or shared inventory access across multiple devices.

* **No Barcode Scanning:** Products must be entered and managed manually.

* **Unsaved Quantity Changes:** Unsaved quantity changes are discarded when the inventory table is refreshed or the application is closed.

---

## Scope Changes

The initial project scope focused on basic product management, inventory tracking, searching, filtering, and local data storage.

During development, additional features and improvements were introduced, including:

* A dashboard displaying inventory statistics.
* A separate Out of Stock status.
* Color-coded stock status indicators.
* A Save button and confirmation dialog for quantity changes.
* Additional product categories.
* A standalone Windows executable for easier access.

Barcode scanning, payment processing, cloud synchronization, and multi-user support remain outside the current project scope.

---

## Future Improvements

* Cloud-based inventory access and synchronization.
* User accounts and role-based access.
* Custom product categories.
* Barcode scanner integration.
* Detailed inventory transaction history and reporting.
* Automatic Product ID generation.

---

## Team & Roles

* **Adrien Cookson:** GUI development, frontend and backend integration, and GUI debugging.

* **Gabriel Mendoza:** Project documentation, requirements specification, and preparation of project deliverables.

* **Aaryak Bashyal:** System architecture, backend development, database implementation, dashboard features, system testing, and debugging.