from flask import Flask, make_response , request
from flask_migrate import Migrate
from models import db, Specialty, Patient, Doctor, Appointment
from flask import jsonify

app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clinic.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

migrate = Migrate(app, db)


@app.route("/")
def index():
    return '<h1>Welcome to The Clinic</h1>'

@app.route('/specialties', methods=['POST'])
def specialty():
    # specialty_name = request.form.get('name')
    data = request.get_json()
    specialty_name = data.get("name")
    
    new_specialty = Specialty(name= specialty_name)
    db.session.add(new_specialty)
    db.session.commit()
    
    return make_response(data, 200)

@app.route('/specialties', methods=['GET'])
def get_all_specialties():
    
    specialties = []
    
    for specialty in Specialty.query.all():
        specialties.append({
            "id": specialty.id, 
            "name": specialty.name
        })
    
    return jsonify(specialties)


@app.route('/patients', methods=['POST'])
def patient():
    data = request.get_json()
    patient_name = data.get("name")
    patient_illness = data.get("illness")
    
    new_patient = Patient(name= patient_name, illness=patient_illness)
    db.session.add(new_patient)
    db.session.commit()
    
    return make_response(data, 200)

@app.route('/patients', methods=['GET'])
def get_all_patients():
    
    patients = []
    
    for patient in Patient.query.all():
        patients.append({
            "id": patient.id, 
            "name": patient.name,
            "illness": patient.illness
        })
    
    return jsonify(patients)



@app.route('/doctors', methods=['POST'])
def doctor():
    data = request.get_json()
    doctor_name = data.get("name")
    specialty_id = data.get("specialty_id")
    
    new_doctor = Doctor(name= doctor_name, specialty_id=specialty_id)
    db.session.add(new_doctor)
    db.session.commit()
    
    return make_response(data, 200)

@app.route('/doctors', methods=['GET'])
def get_all_doctors():
    
    doctors = []
    
    for doctor in Doctor.query.all():
        doctors.append({
            "id": doctor.id, 
            "name": doctor.name,
            "specialty_id": doctor.specialty_id
        })
    
    return jsonify(doctors)


@app.route("/doctors/<int:id>", methods=["DELETE"])
def delete_doctor(id):
    doctor = Doctor.query.get_or_404(id)

    db.session.delete(doctor)   
    db.session.commit()

    return jsonify({"message": "Doctor deleted"}), 200


@app.route('/appointments', methods=['POST'])

def appointment():
    data = request.get_json()
    datetime = data.get("datetime")
    patient_id = data.get("patient_id")
    doctor_id = data.get("doctor_id")
    
    new_appointment = Appointment(datetime= datetime, patient_id=patient_id, doctor_id=doctor_id)
    db.session.add(new_appointment)
    db.session.commit()
    
    return make_response(data, 200)



@app.route('/patients/<int:id>', methods=['PATCH'])
def update_patient_illness(id):
    patient = Patient.query.get_or_404(id)
    data = request.get_json()

    patient.illness = data["illness"]
    db.session.commit()

    return make_response({
        "id": patient.id,
        "name": patient.name,
        "illness": patient.illness
    }, 200)


if __name__ == '__main__':
    app.run(port=5555, debug=True)