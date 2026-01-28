import pdfplumber
import re

def extract_form16_data(filepath):
    full_text = ""

    # Extract clean text using pdfplumber
    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                full_text += text + "\n"

    # Helper function for regex
    def find(pattern):
        match = re.search(pattern, full_text, re.IGNORECASE)
        return match.group(1).strip() if match else None

    data = {
        "employer_details": {
            "name": find(r"Name and address of the Employer.*?\n([A-Z].+)"),
            "address": find(r"Name and address of the Employer.*?\n[A-Z].+\n(.+?)\nTel"),
            "pan": find(r"PAN of the Deductor\s*\n([A-Z0-9]+)"),
            "tan": find(r"TAN of the Deductor\s*\n([A-Z0-9]+)")
        },

        "employee_details": {
            "name": find(r"Name and address of the Employee.*?\n([A-Z ].+)"),
            "address": find(r"Name and address of the Employee.*?\n[A-Z ].+\n(.+?)\nPAN"),
            "pan": find(r"PAN of the Employee.*?\n([A-Z0-9]+)")
        },

        "assessment_information": {
            "assessment_year": find(r"Assessment Year\s*\n([\d-]+)"),
            "period_from": find(r"From\s*\n(\d{2}-[A-Za-z]{3}-\d{4})"),
            "period_to": find(r"To\s*\n(\d{2}-[A-Za-z]{3}-\d{4})")
        },

        "salary_details": {
            "gross_salary_sec17_1": find(r"17\(1\)\s*\n([\d.,]+)"),
            "hra_exemption": find(r"10\(13A\)\s*\n([\d.,]+)"),
            "total_exemptions_sec10": find(r"Total amount of exemption.*?\n([\d.,]+)"),
            "salary_after_exemptions": find(r"Total amount of salary received.*?\n([\d.,]+)"),
            "standard_deduction": find(r"Standard deduction.*?\n([\d.,]+)"),
            "professional_tax": find(r"Tax on employment.*?\n([\d.,]+)"),
            "income_chargeable_under_salaries": find(r"Income chargeable under the head \"Salaries\".*?\n([\d.,]+)")
        },

        "tax_computation": {
            "gross_total_income": find(r"Gross total income.*?\n([\d.,]+)"),
            "taxable_income": find(r"Total taxable income.*?\n([\d.,]+)"),
            "tax_on_total_income": find(r"Tax on total income.*?\n([\d.,]+)"),
            "cess": find(r"Health and education cess.*?\n([\d.,]+)"),
            "total_tax_payable": find(r"Tax payable.*?\n([\d.,]+)"),
            "net_tax_payable": find(r"Net tax payable.*?\n([\d.,]+)"),
            "tds_deducted": find(r"sum of Rs\. ([\d.,]+) \[")
        }
    }

    return data
