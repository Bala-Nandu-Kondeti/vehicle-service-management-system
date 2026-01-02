from flask import Flask, render_template, request, redirect
import os
import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

app = Flask(__name__)

# Create Database Tables
def init_db():
    conn = sqlite3.connect('DB_PATH')
    cursor = conn.cursor()
    
    # Table for Vehicles
    cursor.execute("""CREATE TABLE IF NOT EXISTS vehicles (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        owner TEXT,
                        vehicle_no TEXT,
                        model TEXT)""")

    # Table for Services
    cursor.execute("""CREATE TABLE IF NOT EXISTS services (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        vehicle_id INTEGER,
                        issue TEXT,
                        service_date TEXT,
                        FOREIGN KEY(vehicle_id) REFERENCES vehicles(id))""")
    
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/add_vehicle', methods=['GET', 'POST'])
def add_vehicle():
    if request.method == 'POST':
        owner = request.form['owner']
        vehicle_no = request.form['vehicle_no']
        model = request.form['model']

        conn = sqlite3.connect('DB_PATH')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO vehicles(owner, vehicle_no, model) VALUES (?,?,?)",
                       (owner, vehicle_no, model))
        conn.commit()
        conn.close()
        return redirect('/view_vehicles')

    return render_template('add_vehicle.html')


@app.route('/view_vehicles')
def view_vehicles():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM vehicles")
    data = cursor.fetchall()
    print("VIEW VEHICLES DATA:",data)
    conn.close()
    return render_template('view_vehicles.html', data=data)


@app.route('/add_service', methods=['GET', 'POST'])
def add_service():
    conn = sqlite3.connect('DB_PATH')
    cursor = conn.cursor()
    print("USING DB:",DB_PATH)
    
    cursor.execute("SELECT id, vehicle_no FROM vehicles")
    vehicles = cursor.fetchall()

    if request.method == 'POST':
        vehicle_id = request.form['vehicle_id']
        issue = request.form['issue']
        service_date = request.form['service_date']

        cursor.execute("INSERT INTO services(vehicle_id, issue, service_date) VALUES (?,?,?)",
                       (vehicle_id, issue, service_date))
        conn.commit()
        conn.close()
        return redirect('/view_services')

    conn.close()
    return render_template('add_service.html', vehicles=vehicles)


@app.route('/view_services')
def view_services():
    conn = sqlite3.connect('DB_PATH')
    cursor = conn.cursor()
    cursor.execute("""SELECT services.id, vehicles.vehicle_no, services.issue, services.service_date 
                      FROM services 
                      JOIN vehicles ON services.vehicle_id = vehicles.id""")
    data = cursor.fetchall()
    conn.close()
    return render_template('view_services.html', data=data)


if __name__ == '__main__':
    init_db()
    app.run(debug=True)








