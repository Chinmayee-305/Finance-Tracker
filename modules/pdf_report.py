from fpdf import FPDF
import matplotlib.pyplot as plt
import tempfile
import os


class PDFReport(FPDF):
    def header(self):
        self.set_font("Arial", "B", 14)
        self.cell(200, 10, "Personal Finance Report", ln=True, align='C')
        self.ln(10)

    def add_summary_table(self, summary_df):
        self.set_font("Arial", "B", 12)
        self.cell(200, 10, "Monthly Summary by Category", ln=True)
        self.ln(5)
        self.set_font("Arial", "", 10)
        for i, row in summary_df.iterrows():
            line = f"{row['Month']}: {row['Category']} - Rs.{row['Amount']:.2f}"
            self.cell(200, 8, line, ln=True)

    def add_anomalies(self, anomalies_df):
        self.set_font("Arial", "B", 12)
        self.cell(200, 10, "Unusual Expenses", ln=True)
        self.ln(5)
        self.set_font("Arial", "", 10)
        if anomalies_df.empty:
            self.cell(200, 10, "No anomalies detected.", ln=True)
        else:
            for i, row in anomalies_df.iterrows():
                date_str = row['Date'].strftime("%Y-%m-%d")
                line = f"{date_str} - {row['Description']} - Rs.{row['Amount']:.2f} ({row['Category']})"
                self.cell(200, 8, line, ln=True)

    def add_chart(self, fig, image_path):
        fig.savefig(image_path, dpi=150, bbox_inches='tight')
        self.add_page()
        self.set_font("Arial", "B", 12)
        self.cell(200, 10, "Expense Distribution Chart", ln=True)
        self.ln(5)
        self.image(image_path, x=10, y=30, w=180)


def generate_pdf(summary_df, anomalies_df, fig):
    pdf = PDFReport()
    pdf.add_page()
    pdf.add_summary_table(summary_df)
    pdf.ln(10)
    pdf.add_anomalies(anomalies_df)

    # Save the figure as image
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp_img:
        image_path = tmp_img.name

    pdf.add_chart(fig, image_path)

    # Create PDF output file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_pdf:
        pdf.output(tmp_pdf.name)

    # Clean up chart image
    try:
        os.remove(image_path)
    except Exception as e:
        print(f"Warning: Could not delete temp image: {e}")

    return tmp_pdf.name
