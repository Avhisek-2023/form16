import pdfplumber
import re

def extract_form16_data(filepath):
    full_text = ""

    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            t = page.extract_text()
            if t:
                full_text += t + "\n"
    return full_text            

    # def find(pattern):
    #     m = re.search(pattern, full_text, re.IGNORECASE)
    #     return m.group(1).strip() if m else None

    # data = {
    #     "employer_details": {
    #         "name": find(r"Name and address of the Employer.*?\n([A-Z ].+)"),
    #         "address": find(
    #             r"Name and address of the Employer.*?\n[A-Z ].+\n(.+?\n.+?\n.+?)\n"
    #         ),
    #         "pan": find(r"PAN of the Deductor\s*\n([A-Z0-9]+)"),
    #         "tan": find(r"TAN of the Deductor\s*\n([A-Z0-9]+)")
    #     },

    #     "employee_details": {
    #         "name": find(r"Name and address of the Employee.*?\n([A-Z ].+)"),
    #         "address": find(
    #             r"Name and address of the Employee.*?\n[A-Z ].+\n(.+?\n.+?)\nPAN"
    #         ),
    #         "pan": find(r"PAN of the Employee.*?\n([A-Z0-9]+)")
    #     },

    #     "assessment_information": {
    #         "assessment_year": find(r"Assessment Year\s*\n([\d-]+)"),
    #         "period_from": find(r"From\s*\n(\d{2}-[A-Za-z]{3}-\d{4})"),
    #         "period_to": find(r"To\s*\n(\d{2}-[A-Za-z]{3}-\d{4})")
    #     },

    #     "salary_details": {
    #         "gross_salary_sec17_1": find(r"section 17\(1\)\)?\s*([0-9.,]+)"),
    #         "hra_exemption": find(r"10\(13A\)\)?\s*([0-9.,]+)"),
    #         "total_exemptions_sec10": find(r"Total amount of exemption.*?\s([0-9.,]+)"),
    #         "salary_after_exemptions": find(r"Total amount of salary received.*?\s([0-9.,]+)"),
    #         "standard_deduction": find(r"Standard deduction.*?\s([0-9.,]+)"),
    #         "professional_tax": find(r"Tax on employment.*?\s([0-9.,]+)"),
    #         "income_chargeable_under_salaries": find(r"Income chargeable under the head.*?\s([0-9.,]+)")
    #     },

    #     "tax_computation": {
    #         "gross_total_income": find(r"Gross total income.*?\s([0-9.,]+)"),
    #         "taxable_income": find(r"Total taxable income.*?\s([0-9.,]+)"),
    #         "tax_on_total_income": find(r"Tax on total income.*?\s([0-9.,]+)"),
    #         "cess": find(r"Health and education cess.*?\s([0-9.,]+)"),
    #         "total_tax_payable": find(r"Tax payable.*?\s([0-9.,]+)"),
    #         "net_tax_payable": find(r"Net tax payable.*?\s([0-9.,]+)"),
    #         "tds_deducted": find(r"sum of Rs\. ([0-9.,]+)")
    #     }
    # }

    # return data
