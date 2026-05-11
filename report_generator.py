from fpdf import FPDF
from datetime import datetime

def create_report(result):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", size=14)

    pdf.cell(200, 10, "PhishGuard Report", ln=True)

    pdf.cell(200, 10, f"Date: {datetime.now()}", ln=True)

    pdf.cell(200, 10, f"Verdict: {result['verdict']}", ln=True)

    pdf.cell(200, 10, f"Threat Score: {result['score']}", ln=True)

    pdf.cell(200, 10, f"Confidence: {result['confidence']}%", ln=True)

    pdf.output("reports/report.pdf")