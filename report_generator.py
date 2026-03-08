from fpdf import FPDF

def generate_report(symptoms, result):

    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", size=12)

    pdf.cell(200,10,"AI Health Triage Report",ln=True)

    pdf.cell(200,10,f"Symptoms: {symptoms}",ln=True)

    pdf.multi_cell(0,10,result)

    file_name = "patient_report.pdf"
    pdf.output(file_name)

    return file_name