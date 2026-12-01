# Defence Inventory Management System

A responsive academic inventory-management project built with **Python Flask, SQLite, HTML/CSS and C++**.

## Features
- Add, search, edit and delete inventory records
- Track category, quantity, storage location and serviceability
- Dashboard statistics: total records, total units, low stock and items needing attention
- Activity log
- JSON API at `/api/inventory`
- C++ DSA module demonstrating a custom HashTable, Binary Search Tree and Merge Sort
- Responsive interface for laptop and mobile browsers

## Technology
- Python + Flask: web application and routes
- SQLite: persistent local database (`defence_inventory.db`, auto-created)
- HTML/CSS: user interface
- C++17: DSA module in `inventory_core.cpp`

## Run Python web app
Install Python 3.10+ and open this folder in VS Code terminal:

```bash
python -m venv .venv
```
Windows:
```bash
.venv\\Scripts\\activate
```
macOS/Linux:
```bash
source .venv/bin/activate
```
Then:
```bash
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`.

To open on your phone on the same Wi-Fi, find your laptop's local IPv4 address (Windows: `ipconfig`) and visit `http://LAPTOP-IP:5000`. Allow Python through the firewall if prompted. Do not expose this demo server to the public internet.

## Compile and run C++ DSA module
Install a C++17 compiler (g++ / MinGW-w64).

Windows MinGW:
```bash
g++ -std=c++17 inventory_core.cpp -o inventory_core.exe
inventory_core.exe
```
Linux/macOS:
```bash
g++ -std=c++17 inventory_core.cpp -o inventory_core
./inventory_core
```
Then visit `/cpp-demo` in the web app to display the C++ output. If not compiled, the page explains what to do.

## DSA concepts
- **Custom HashTable:** key-based item lookup, average O(1) under good hashing.
- **Binary Search Tree:** in-order traversal displays records sorted by ID; average O(log n) insert, worst O(n).
- **Merge Sort:** sorts sample stock by quantity in O(n log n).

## GitHub upload
Create a new repository on GitHub named `Defence-Inventory-System`. Do not initialize it with a README if you already have this project README. In the VS Code terminal, from this project folder:

```bash
git init
git add .
git commit -m "Initial Defence Inventory System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Defence-Inventory-System.git
git push -u origin main
```
Replace `YOUR-USERNAME` with your GitHub username. Sign in when Git prompts you.

## Academic prototype note
This is a demonstration project. It uses sample inventory records on first run. It is not an operational military logistics system and has no real classified or sensitive information.
