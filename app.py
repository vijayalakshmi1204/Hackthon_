import streamlit as st
import pandas as pd
from PIL import Image
import requests
import speech_recognition as sr

# -------- PAGE CONFIG --------
st.set_page_config(page_title="AI Rural Health System", layout="wide")

# -------- STYLE --------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ffe6eb, #ffd9e0); /* soft pale pink */
}
h1 { color:#0c2461; text-align:center; font-size:40px; font-weight:bold; }
h2,h3 { color:#1e3799; text-align:center; }
.stButton>button {
    background: linear-gradient(90deg,#1e90ff,#0073e6); /* professional blue gradient */
    color:white;
    border:none;
    border-radius:12px;
    padding:10px 20px;
    font-size:16px;
    font-weight:bold;
    margin:5px;
}
</style>
""", unsafe_allow_html=True)

# -------- LANGUAGE --------
language = st.selectbox("Language / மொழி / भाषा", ["English","Tamil","Hindi"])

text = {
"English":{
"title":"AI Rural Health Triage System",
"login":"Login",
"register":"Register",
"home":"Home",
"patient":"Patient",
"username":"Username",
"password":"Password",
"create":"Create Account",
"welcome":"Welcome to AI Rural Health System",
"name":"Patient Name",
"age":"Age",
"gender":"Gender",
"doctor":"Select Doctor",
"symptoms":"Enter Symptoms",
"voice":"Voice Input",
"upload":"Upload Symptom Image",
"submit":"Submit",
"logout":"Logout",
"danger":"🚨 EMERGENCY ALERT",
"normal":"🟢 Normal Condition",
"consultation":"Doctor Consultation"
},
"Tamil":{
"title":"AI கிராம மருத்துவ அமைப்பு",
"login":"உள்நுழை",
"register":"பதிவு செய்",
"home":"முகப்பு",
"patient":"நோயாளர்",
"username":"பயனர் பெயர்",
"password":"கடவுச்சொல்",
"create":"கணக்கு உருவாக்கு",
"welcome":"AI கிராம மருத்துவ அமைப்புக்கு வரவேற்கிறோம்",
"name":"நோயாளர் பெயர்",
"age":"வயது",
"gender":"பாலினம்",
"doctor":"மருத்துவர் தேர்வு",
"symptoms":"அறிகுறிகள்",
"voice":"குரல் பதிவு",
"upload":"அறிகுறி படம் பதிவேற்று",
"submit":"சமர்ப்பிக்க",
"logout":"வெளியேறு",
"danger":"🚨 அவசர நிலை",
"normal":"🟢 சாதாரண நிலை",
"consultation":"மருத்துவர் ஆலோசனை"
},
"Hindi":{
"title":"AI ग्रामीण स्वास्थ्य प्रणाली",
"login":"लॉगिन",
"register":"रजिस्टर",
"home":"होम",
"patient":"मरीज",
"username":"यूज़रनेम",
"password":"पासवर्ड",
"create":"अकाउंट बनाएं",
"welcome":"AI ग्रामीण स्वास्थ्य प्रणाली में आपका स्वागत है",
"name":"मरीज का नाम",
"age":"उम्र",
"gender":"लिंग",
"doctor":"डॉक्टर चुनें",
"symptoms":"लक्षण लिखें",
"voice":"आवाज़ इनपुट",
"upload":"लक्षण की फोटो अपलोड करें",
"submit":"सबमिट",
"logout":"लॉगआउट",
"danger":"🚨 आपातकाल",
"normal":"🟢 सामान्य स्थिति",
"consultation":"डॉक्टर परामर्श"
}
}

t = text[language]

# -------- SESSION STATE --------
if "page" not in st.session_state:
    st.session_state.page = "home"
if "selected_doctor" not in st.session_state:
    st.session_state.selected_doctor = None
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# -------- VOICE FUNCTION --------
def get_voice():
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            st.info("Speak now")
            r.adjust_for_ambient_noise(source)
            audio = r.listen(source)
            return r.recognize_google(audio)
    except:
        return "Voice not recognized"

# -------- ANALYZE SYMPTOMS FUNCTION --------
def analyze_symptoms(sym):
    s = sym.lower()
    if "chest pain" in s or "heart" in s:
        return "danger","Possible Heart Attack"
    elif "breathing" in s or "asthma" in s:
        return "danger","Possible Lung Infection / Breathing Issue"
    elif "fever" in s:
        return "normal","Fever - Monitor & Rest"
    elif "cold" in s or "cough" in s:
        return "normal","Cold / Cough - Monitor & Rest"
    else:
        return "normal","General Symptoms - Consult Doctor"

# -------- DOCTOR CONSULT FUNCTION --------
def doctor_consult(symptoms, doctor):
    s = symptoms.lower()
    advice = ""
    if "chest pain" in s or "heart" in s:
        advice = f"⚠️ Problem: Possible Heart Issue\n🩺 Doctor: {doctor}\n💊 Call emergency immediately."
    elif "fever" in s:
        advice = f"⚠️ Problem: Fever\n🩺 Doctor: {doctor}\n💊 Take paracetamol, stay hydrated."
    elif "cold" in s or "cough" in s:
        advice = f"⚠️ Problem: Cold / Cough\n🩺 Doctor: {doctor}\n💊 Take cough syrup, rest."
    elif "breathing" in s or "asthma" in s:
        advice = f"⚠️ Problem: Possible Lung Infection\n🩺 Doctor: {doctor}\n💊 Use inhaler, seek hospital."
    else:
        advice = f"⚠️ Problem: General Symptoms\n🩺 Doctor: {doctor}\n💊 Monitor & rest."
    return advice

# -------- HEADER --------
st.markdown(f"<h1>🩺 {t['title']}</h1>", unsafe_allow_html=True)
st.markdown(f"<h3>{t['welcome']}</h3>", unsafe_allow_html=True)

# -------- NAV BUTTONS --------
col1,col2,col3,col4 = st.columns(4)
with col1: 
    if st.session_state.logged_in:
        if st.button(t["logout"], key="nav_logout"):
            st.session_state.logged_in = False
            st.session_state.page = "login"
            st.success("Logged out")
    else:
        if st.button(t["login"], key="nav_login"):
            st.session_state.page="login"
with col2:
    if not st.session_state.logged_in:
        if st.button(t["register"], key="nav_register"):
            st.session_state.page="register"
with col3:
    if st.button(t["home"], key="nav_home"):
        if st.session_state.logged_in:
            st.session_state.page="home"
        else:
            st.warning("Please login first")
            st.session_state.page="login"
with col4:
    if st.button(t["patient"], key="nav_patient"):
        if st.session_state.logged_in:
            st.session_state.page="patient"
        else:
            st.warning("Please login first")
            st.session_state.page="login"

# -------- LOGIN PAGE --------
def login_page():
    st.subheader(t["login"])
    username = st.text_input(t["username"], key="login_username")
    password = st.text_input(t["password"], type="password", key="login_password")
    if st.button(t["login"], key="login_button"):
        if username=="" or password=="":
            st.warning("Fill all fields")
        else:
            st.success("Login Success ✅")
            st.session_state.logged_in = True
            st.session_state.page="home"

# -------- REGISTER PAGE --------
def register_page():
    st.subheader(t["register"])
    username = st.text_input(t["username"], key="reg_username")
    password = st.text_input(t["password"], type="password", key="reg_password")
    if st.button(t["create"], key="create_button"):
        if username=="" or password=="":
            st.warning("Fill all fields")
        elif len(password)<8:
            st.warning("Password must be at least 8 characters")
        else:
            st.success("Account Created ✅")
            st.session_state.page="login"

# -------- HOME PAGE --------
def home_page():
    st.header("🏥 Our Doctors")
    doctor_images = [
        "https://images.unsplash.com/photo-1582750433449-648ed127bb54",
        "https://images.unsplash.com/photo-1594824476967-48c8b964273f",
        "https://images.unsplash.com/photo-1559839734-2b71ea197ec2",
        "https://images.unsplash.com/photo-1537368910025-700350fe46c7"
    ]
    doctor_names = ["General Doctor","Heart Specialist","Skin Specialist","ENT Specialist"]
    cols = st.columns(4)
    for i,col in enumerate(cols):
        img = Image.open(requests.get(doctor_images[i], stream=True).raw)
        img = img.resize((200, 250))
        col.image(img)
        if col.button(f"Consult {doctor_names[i]}", key=f"consult_{i}"):
            st.session_state.page="patient"
            st.session_state.selected_doctor=doctor_names[i]

# -------- PATIENT PAGE --------
def patient_page():
    st.header("Patient Form")
    name = st.text_input(t["name"])
    age = st.number_input(t["age"],1,120)
    gender = st.radio(t["gender"],["Male","Female"])
    departments = ["General Doctor","Heart Specialist","Skin Specialist","ENT Specialist"]
    doctor_default = st.session_state.selected_doctor or "General Doctor"
    dept = st.selectbox("Select Department / Doctor", departments, index=departments.index(doctor_default))
    symptoms = st.text_area(t["symptoms"])

    if st.button("🎤 "+t["voice"], key="voice_button"):
        voice = get_voice()
        st.write("Voice Input:", voice)
        symptoms = voice

    image = st.file_uploader(t["upload"], type=["jpg","png","jpeg"], key="symptom_image")
    if image:
        img = Image.open(image)
        st.image(img, width=250)

    st.subheader("📅 Book Appointment")
    appointment_date = st.date_input("Select Date", key="appt_date")
    appointment_time = st.time_input("Select Time", key="appt_time")

    if st.button(t["submit"], key="submit_button"):
        status, summary = analyze_symptoms(symptoms)
        if status=="danger":
            st.error(t["danger"])
        else:
            st.success(t["normal"])
        st.subheader("Summary / Status")
        st.write(summary)
        consultation_text = doctor_consult(symptoms, dept)
        st.subheader(f"{t['consultation']} ({dept})")
        st.text(consultation_text)
        st.subheader("Nearby Hospital")
        data = pd.DataFrame({"lat":[11.1085],"lon":[79.6526]})
        st.map(data)

    if st.button("📌 Book Appointment", key="book_appt"):
        st.success(f"✅ Appointment Booked!\n\nDepartment: {dept}\nDate: {appointment_date}\nTime: {appointment_time}")

# -------- PAGE ROUTER --------
page = st.session_state.get("page","home")
if page in ("home","patient") and not st.session_state.logged_in:
    st.warning("You must be logged in to access that page.")
    page = "login"
    st.session_state.page = "login"

if page=="login":
    login_page()
elif page=="register":
    register_page()
elif page=="home":
    home_page()
elif page=="patient":
    patient_page()