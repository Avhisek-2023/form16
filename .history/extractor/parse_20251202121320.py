import re
from PyPDF2 import PdfReader

def extract_form16_data(filepath):
    reader = PdfReader(filepath)
    full_text = ""

    # Extract ALL text from PDF
    for page in reader.pages:
        full_text += page.extract_text() + "\n"

    # ------------------------------
    # REGEX PATTERNS (Based on your sample Form 16)
    # ------------------------------

    def find(pattern):
        match = re.search(pattern, full_text, re.IGNORECASE)
        return match.group(1).strip() if match else None

    data = {
        # Employer Info
        "employer_details": {
            "name": find(r"Name and address of the Employer.*?\n([A-Z].+)"),
            "address": find(r"Name and address of the Employer.*?\n[A-Z].+\n(.+?)\nTel"),
            "pan": find(r"PAN of the Deductor\s+([A-Z0-9]+)"),
            "tan": find(r"TAN of the Deductor\s+([A-Z0-9]+)")
        },

        # Employee Info
        "employee_details": {
            "name": find(r"Name and address of the Employee.*?\n([A-Z].+)"),
            "address": find(r"Name and address of the Employee.*?\n[A-Z].+\n(.+?)\nPAN"),
            "pan": find(r"PAN of the Employee.*?\s([A-Z0-9]+)")
        },

        # Assessment
        "assessment_information": {
            "assessment_year": find(r"Assessment Year\s+([\d-]+)"),
            "period_from": find(r"From\s+(\d{2}-[A-Za-z]{3}-\d{4})"),
            "period_to": find(r"To\s+(\d{2}-[A-Za-z]{3}-\d{4})")
        },

        # Salary Details Part B
        "salary_details": {
            "gross_salary_sec17_1": find(r"Salary as per provisions.*?17\(1\)\s+([\d.]+)"),
            "hra_exemption": find(r"House rent allowance.*?10\(13A\)\s+([\d.]+)"),
            "total_exemptions_sec10": find(r"Total amount of exemption.*?10.*?\s([\d.]+)"),
            "salary_after_exemptions": find(r"Total amount of salary received.*?\s([\d.]+)"),
            "standard_deduction": find(r"Standard deduction.*?16\(ia\)\s+([\d.]+)"),
            "professional_tax": find(r"Tax on employment.*?16\(iii\)\s+([\d.]+)"),
            "income_chargeable_under_salaries": find(r"Income chargeable under the head \"Salaries\".*?\s([\d.]+)")
        },

        # Deductions
        "deductions": {
            "chapter6A_total": find(r"Aggregate of deductible amount under Chapter VI-A.*?\s([\d.]+)"),
            "deduction_80C": find(r"80C.*?\s([\d.]+)")
        },

        # Tax computation
        "tax_computation": {
            "gross_total_income": find(r"Gross total income.*?\s([\d.]+)"),
            "taxable_income": find(r"Total taxable income.*?\s([\d.]+)"),
            "tax_on_total_income": find(r"Tax on total income\s+([\d.]+)"),
            "cess": find(r"cess\s+([\d.]+)"),
            "total_tax_payable": find(r"Tax payable.*?\s([\d.]+)"),
            "relief_89": find(r"Relief under section 89.*?\s([\d.]+)"),
            "net_tax_payable": find(r"Net tax payable.*?\s([\d.]+)"),
            "tds_deducted": find(r"has been deducted and a sum of Rs\. ([\d.]+)")
        }
    }

    return data
