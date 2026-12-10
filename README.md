# Inventory Management System

A desktop inventory tracking application built with **Python 3**, **PySide6**, and **SQLite**. Designed with a clean separation between the frontend GUI and backend database logic, allowing users to add, edit, remove, filter, and adjust product stock in real time.

---

## Prerequisites

Before installing or running the application from source, ensure your system meets the following requirements:

* **Operating System:** Windows 10/11
* **Python:** Python 3.10 or higher (tested on Python 3.14)
* **Package Manager:** `pip` (included with standard Python installations)
* **Dependencies:**
  * `PySide6` (Qt for Python GUI framework)
  * `sqlite3` (included in Python's standard library)

---

## Installation & Configuration
### 1. Install Python 3.14 (Windows)
1. Download the **Python 3.14 Windows installer (64-bit)** from [python.org/downloads](https://python.org).
2. Run the installer and **check the box for "Add python.exe to PATH"** before clicking **Install Now**.
3. Open PowerShell or Command Prompt and verify the installation:
   ```powershell
   python --version
   pip --version
   ```
> **Alternative (MSYS2 UCRT64 Users Only):** If you are using MSYS2 instead of standard Windows Python, open the **MSYS2 UCRT64** terminal and install Python and PySide6 via `pacman`:
> ```bash
> pacman -S mingw-w64-ucrt-x86_64-python mingw-w64-ucrt-x86_64-pyside6
> ```

### 2. Clone the Repository & Install PySide6
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd Final-project-Software-engineering
   ```

2. **Install required dependencies:**
   ```bash
   pip install PySide6
   ```

3. **Database Configuration:**
   * No manual database setup is required. On first launch, `database.py` automatically creates and initializes `inventory.db` in the root directory.

---

## Sample Use Walkthrough

1. **Launch the App:** Run `python main.py` to open the main inventory table.
2. **Add an Item:**
   * Click **+ Add Product** in the top-right corner.
   * Enter **Product ID:** `EL-001`, **Product Name:** `Wireless Mouse`, **Category:** `Electronics`, **Initial Qty:** `15`, **Alert Floor:** `5`.
   * Click **Save Product**. The table immediately displays `Wireless Mouse` (`ID: EL-001`) with a green **In Stock** status.
3. **Adjust Stock Quickly:**
   * Click the down arrow on the `Wireless Mouse` quantity spinbox in the main table to reduce quantity to `5` and click the `save` icon.
   * The status automatically switches to **Low Stock** in orange, and the change is saved to `inventory.db`.
4. **Search & Filter:**
   * Select `Electronics` in the category dropdown and type `Mouse` in the search bar to isolate matching items.
5. **Edit or Remove:**
   * Click the `Wireless Mouse` row, click **Edit Product**, update the name or threshold, and click **Update Product** (or click **Remove Product** and confirm **Yes** to delete it).

---

## Known Limitations
* **Fixed Product Categories:** Categories are currently predefined in the UI dropdown (`Electronics`, `Apparel`, `Logistics`, `Office Supplies`, `...`) and cannot be dynamically added or renamed from within the interface.
* **Immutable Product IDs:** Once a product is created, its `Product ID` is locked during editing to preserve database integrity. Changing a Product ID requires removing the item and recreating it.
* **Product ID is not generated:** `Product ID` must be typed manually and is not automatically created upon creation.
* **No Pricing or Financial Tracking:** The system tracks product names, IDs, categories, stock quantities, and low-stock thresholds, but does not store unit prices, total inventory valuation, or sales revenue.
* **No Audit History or User Accounts:** There is no login/authentication system or transaction log tracking who added, edited, or adjusted stock quantities and when those changes occurred.

## Team & Roles

* **UI / Frontend & Integration:** Adrien Cookson
* **Backend & Database:** Gabe Mendoza, Aaryak Bashyal
