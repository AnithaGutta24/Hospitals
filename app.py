#step-1:importing modules
from flask import Flask, render_template
import sqlite3
#step-2:app creation and
app = Flask(__name__)
db_name='hospital.db'
#step-3:db_initialization
def init_db():
    conn = sqlite3.connect(db_name)
    cursor=conn.cursor()
    cursor.execute('''create table if not exists users(
    UID Integer primary key autoincrement,
    UNAME text not null,
    email text check (email like '%@gmail.com'),
    phone text not null,
    role text default 'demo_user',
    specialization text default 'NA',
    experience integer default 2,
    salary real default 5000
    );''')
    cursor.execute('select count(*) from users')
    if cursor.fetchone()[0]==0:
        seed_users=[(
                "Dhanush",
                "DH@gmail.com",
                "8901239016",
                "surgeon doctor",
                "Cardio & Neuro",
                12,
                150000,
            ),
            (
                "Lingaran",
                "LM@gmail.com",
                "8901239023",
                "surgeon doctor",
                "Gynecologist & Orthopedic",
                10,
                135000,
            ),
            (
                "Suresh",
                "SH@gmail.com",
                "8912349016",
                "surgeon doctor",
                "Cardio & Neuro",
                8,
                120000,
            ),
            # General Doctors
            (
                "Dr. Ramesh",
                "ramesh.doc@gmail.com",
                "9876543210",
                "general doctor",
                "General Medicine",
                6,
                85000,
            ),
            (
                "Dr. Anitha",
                "anitha.med@gmail.com",
                "9876543211",
                "general doctor",
                "Pediatrics",
                5,
                80000,
            ),
            # Therapists
            (
                "Chiranjeevi",
                "MStar@gmail.com",
                "8901239123",
                "Therapist",
                "Psychiatrist",
                15,
                95000,
            ),
            # Compounders
            (
                "Rajesh Kumar",
                "rajesh.c@gmail.com",
                "9123456780",
                "compounder",
                "Pharmacy & Doses",
                4,
                30000,
            ),
            (
                "Sunitha Rao",
                "sunitha.comp@gmail.com",
                "9123456781",
                "compounder",
                "First Aid & Dressing",
                3,
                28000,
            ),
            # Maintenance Staff
            (
                "Venkatesh",
                "venky.maint@gmail.com",
                "9000111222",
                "maintainerStaff",
                "Sanitation & Hygiene",
                5,
                22000,
            ),
            (
                "Kalyan",
                "kalyan.maint@gmail.com",
                "9000111223",
                "maintainerStaff",
                "Equipment Maintenance",
                7,
                25000,
            ),
]
        cursor.executemany(''' insert into users(uname,email,phone,role,specialization,experience,salary)
         values (?,?,?,?,?,?,?)''',seed_users)
        conn.commit()
    conn.close()
#step-4:routing
@app.route("/dashboard")
def dashboard():
    conn= sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute('select * from users')
    dataRecords=cursor.fetchall()
    conn.close()
    return render_template('dashboard.html',users=dataRecords)
#step-5:app run and debug
if __name__ =='__main__':
    init_db()
    app.run(debug=True)
