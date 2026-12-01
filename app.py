from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import sqlite3, os, subprocess, json
from datetime import datetime

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB = "defence_inventory.db"

def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS inventory(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL,
            category TEXT NOT NULL,
            quantity INTEGER NOT NULL DEFAULT 0,
            unit TEXT NOT NULL DEFAULT 'units',
            location TEXT NOT NULL,
            condition_status TEXT NOT NULL DEFAULT 'Serviceable',
            updated_at TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS activity(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        """)
        if con.execute("SELECT COUNT(*) FROM inventory").fetchone()[0] == 0:
            demo = [
                ("First Aid Kit","Medical",45,"kits","Store A","Serviceable"),
                ("Radio Set","Communication",12,"sets","Armoury","Serviceable"),
                ("Field Tent","Shelter",7,"units","Store B","Needs Repair"),
                ("Water Container","Supply",30,"containers","Store A","Serviceable"),
            ]
            con.executemany("""INSERT INTO inventory
                (item_name,category,quantity,unit,location,condition_status,updated_at)
                VALUES(?,?,?,?,?,?,?)""", [(*x,datetime.now().strftime("%Y-%m-%d %H:%M")) for x in demo])

def log(message):
    with connect() as con:
        con.execute("INSERT INTO activity(message,created_at) VALUES(?,?)",
                    (message,datetime.now().strftime("%Y-%m-%d %H:%M")))

@app.route("/")
def dashboard():
    q=request.args.get("q","").strip()
    category=request.args.get("category","")
    sql="SELECT * FROM inventory WHERE 1=1"
    args=[]
    if q:
        sql += " AND (item_name LIKE ? OR CAST(id AS TEXT)=?)"
        args += [f"%{q}%",q]
    if category:
        sql += " AND category=?"; args.append(category)
    sql += " ORDER BY id DESC"
    with connect() as con:
        items=con.execute(sql,args).fetchall()
        total=con.execute("SELECT COUNT(*) FROM inventory").fetchone()[0]
        units=con.execute("SELECT COALESCE(SUM(quantity),0) FROM inventory").fetchone()[0]
        low=con.execute("SELECT COUNT(*) FROM inventory WHERE quantity<=10").fetchone()[0]
        repair=con.execute("SELECT COUNT(*) FROM inventory WHERE condition_status!='Serviceable'").fetchone()[0]
        categories=con.execute("SELECT DISTINCT category FROM inventory ORDER BY category").fetchall()
        activities=con.execute("SELECT * FROM activity ORDER BY id DESC LIMIT 6").fetchall()
    return render_template("index.html",items=items,total=total,units=units,low=low,
                           repair=repair,categories=categories,activities=activities,q=q,selected=category)

@app.route("/add",methods=["POST"])
def add_item():
    name=request.form.get("item_name","").strip()
    if not name:
        flash("Item name is required.","error"); return redirect(url_for("dashboard"))
    try: qty=int(request.form.get("quantity",0))
    except ValueError: qty=-1
    if qty<0:
        flash("Quantity must be zero or more.","error"); return redirect(url_for("dashboard"))
    data=(name,request.form.get("category","General"),qty,request.form.get("unit","units"),
          request.form.get("location","Not assigned"),request.form.get("condition_status","Serviceable"),
          datetime.now().strftime("%Y-%m-%d %H:%M"))
    with connect() as con:
        con.execute("""INSERT INTO inventory(item_name,category,quantity,unit,location,condition_status,updated_at)
                       VALUES(?,?,?,?,?,?,?)""",data)
    log(f"Added inventory item: {name} (quantity {qty})")
    flash("Inventory item added successfully.","success")
    return redirect(url_for("dashboard"))

@app.route("/edit/<int:item_id>",methods=["GET","POST"])
def edit_item(item_id):
    with connect() as con:
        item=con.execute("SELECT * FROM inventory WHERE id=?",(item_id,)).fetchone()
        if not item: flash("Item not found.","error"); return redirect(url_for("dashboard"))
        if request.method=="POST":
            try: qty=int(request.form.get("quantity",0))
            except ValueError: qty=-1
            if qty<0:
                flash("Quantity must be zero or more.","error")
                return redirect(url_for("edit_item",item_id=item_id))
            name=request.form.get("item_name","").strip()
            if not name: flash("Item name is required.","error"); return redirect(url_for("edit_item",item_id=item_id))
            con.execute("""UPDATE inventory SET item_name=?,category=?,quantity=?,unit=?,location=?,
                           condition_status=?,updated_at=? WHERE id=?""",
                        (name,request.form["category"],qty,request.form["unit"],request.form["location"],
                         request.form["condition_status"],datetime.now().strftime("%Y-%m-%d %H:%M"),item_id))
            log(f"Updated inventory item: {name}")
            flash("Item updated.","success")
            return redirect(url_for("dashboard"))
    return render_template("edit.html",item=item)

@app.route("/delete/<int:item_id>",methods=["POST"])
def delete_item(item_id):
    with connect() as con:
        item=con.execute("SELECT item_name FROM inventory WHERE id=?",(item_id,)).fetchone()
        if item:
            con.execute("DELETE FROM inventory WHERE id=?",(item_id,))
            log(f"Deleted inventory item: {item['item_name']}")
            flash("Item deleted.","success")
    return redirect(url_for("dashboard"))

@app.route("/api/inventory")
def api_inventory():
    with connect() as con:
        rows=con.execute("SELECT * FROM inventory ORDER BY id").fetchall()
    return jsonify([dict(x) for x in rows])

@app.route("/cpp-demo")
def cpp_demo():
    """Runs the C++ algorithm demo if compiled; otherwise explains how to compile it."""
    exe="inventory_core.exe" if os.name=="nt" else "./inventory_core"
    if os.path.exists(exe):
        try:
            result=subprocess.run([exe],capture_output=True,text=True,timeout=5)
            return render_template("cpp.html",output=result.stdout or result.stderr,available=True)
        except Exception as e:
            return render_template("cpp.html",output=str(e),available=False)
    return render_template("cpp.html",output="C++ program is not compiled yet. Follow the README compile steps.",available=False)

if __name__=="__main__":
    init_db()
    app.run(host="0.0.0.0",port=5000,debug=True)
