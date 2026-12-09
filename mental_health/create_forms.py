from __future__ import unicode_literals
import frappe

def create_doctypes():
    module = "Mental_Health_Department"

    forms = [
        {
            "name": "Study Log",
            "title": "Study Log or Checklist",
            "fields": [
                {"fieldname": "serial_number", "label": "अनुक्रमांक", "fieldtype": "Data"},
                {"fieldname": "registration_number", "label": "नोंदणी क्रमांक", "fieldtype": "Data"},
                {"fieldname": "date", "label": "तारीख", "fieldtype": "Date"},
                {"fieldname": "patient_name", "label": "नाव", "fieldtype": "Data"},
                {"fieldname": "consent_sheet_filled", "label": "संमतीपत्राची एक्सेल शीट भरली का?", "fieldtype": "Select", "options": "होय\nनाही"},
                {"fieldname": "glific_issue", "label": "Glific Flow मध्ये काही अडचण आली होती का?", "fieldtype": "Select", "options": "होय\nनाही"},
                {"fieldname": "issue_sheet_filled", "label": "जर अडचण आली असेल, तर अडचणीची एक्सेल शीट भरली होती का?", "fieldtype": "Select", "options": "होय\nनाही"},
                {"fieldname": "visited_doctor", "label": "रुग्ण डॉक्टरांकडे गेला होता का?", "fieldtype": "Select", "options": "होय\nनाही"},
                {"fieldname": "doctor_response_sheet_filled", "label": "डॉक्टरांनी त्यांना दिलेली रिस्पॉन्स शीट भरली का?", "fieldtype": "Select", "options": "होय\nनाही"},
                {"fieldname": "doctor_wrote_all_4_things", "label": "डॉक्टरांनी सर्व ४ही गोष्टी (स्क्रीनिंग, निदान, आरोग्य-शिक्षण, उपचार) लिहिल्या का?", "fieldtype": "Select", "options": "होय\nनाही"},
                {"fieldname": "free_medicines_given", "label": "रुग्णाला मोफत औषधे देण्यात आली होती का?", "fieldtype": "Select", "options": "होय\nनाही"}
            ]
        },
        {
            "name": "Adverse Event Register",
            "title": "Adverse Event Register",
            "fields": [
                {"fieldname": "serial_number", "label": "Serial Number", "fieldtype": "Data"},
                {"fieldname": "registration_number", "label": "Registration Number", "fieldtype": "Data"},
                {"fieldname": "date", "label": "Date", "fieldtype": "Date"},
                {"fieldname": "patient_name", "label": "Name", "fieldtype": "Data"},
                {"fieldname": "reported_by", "label": "Who reported the adverse event?", "fieldtype": "Data"},
                {"fieldname": "adverse_event", "label": "Adverse event reported", "fieldtype": "Small Text"},
                {"fieldname": "classification", "label": "Classification of adverse event", "fieldtype": "Data"},
                {"fieldname": "reporting_required_to", "label": "Reporting required to whom?", "fieldtype": "Data"},
                {"fieldname": "reporting_done", "label": "Was the reporting done for the adverse event?", "fieldtype": "Select", "options": "Yes\nNo"},
                {"fieldname": "who_did_reporting", "label": "Who did the reporting for the adverse event?", "fieldtype": "Data"},
                {"fieldname": "time_taken", "label": "Time taken to report the adverse event?", "fieldtype": "Data"}
            ]
        },
        {
            "name": "Excluded Patient",
            "title": "Excluded patients MHAEC Study",
            "fields": [
                {"fieldname": "serial_number", "label": "Serial Number", "fieldtype": "Data"},
                {"fieldname": "registration_number", "label": "Registration Number", "fieldtype": "Data"},
                {"fieldname": "date", "label": "Date", "fieldtype": "Date"},
                {"fieldname": "patient_name", "label": "Name", "fieldtype": "Data"},
                {"fieldname": "reason_for_exclusion", "label": "Reason for Exclusion", "fieldtype": "Small Text"}
            ]
        },
        {
            "name": "Informed Consent MHAEC",
            "title": "Informed Consent MHAEC Study",
            "fields": [
                {"fieldname": "serial_number", "label": "अनुक्रमांक", "fieldtype": "Data"},
                {"fieldname": "registration_number", "label": "नोंदणी क्रमांक", "fieldtype": "Data"},
                {"fieldname": "date", "label": "तारीख", "fieldtype": "Date"},
                {"fieldname": "patient_name", "label": "नाव", "fieldtype": "Data"},
                {"fieldname": "consent_type", "label": "संमतीचा प्रकार (मौखिक/लेखी)", "fieldtype": "Select", "options": "मौखिक\nलेखी"},
                {"fieldname": "consent_taken_by", "label": "संमती कोणी घेतली?", "fieldtype": "Data"},
                {"fieldname": "witness", "label": "साक्षीदार कोण होता?", "fieldtype": "Data"},
                {"fieldname": "copy_given", "label": "रुग्णाला संमतीपत्राची एक प्रत देण्यात आली का?", "fieldtype": "Select", "options": "होय\nनाही"},
                {"fieldname": "info_sheet_given", "label": "रुग्णाला सहभागी माहिती पत्रक देण्यात आली का?", "fieldtype": "Select", "options": "होय\nनाही"}
            ]
        }
    ]

    for form in forms:
        if not frappe.db.exists("DocType", form["name"]):
            doc = frappe.get_doc({
                "doctype": "DocType",
                "name": form["name"],
                "module": module,
                "custom": 0,
                "autoname": "autoincrement",
                "fields": form["fields"],
                "permissions": [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1}]
            })
            doc.insert()
            frappe.db.commit()
            print(f"Created DocType {form['name']}")
        else:
            print(f"DocType {form['name']} already exists")
            
        if not frappe.db.exists("Web Form", form["name"]):
            web_form_fields = []
            for field in form["fields"]:
                web_form_fields.append({
                    "fieldname": field["fieldname"],
                    "fieldtype": field["fieldtype"],
                    "label": field["label"],
                    "options": field.get("options", "")
                })

            web_form = frappe.get_doc({
                "doctype": "Web Form",
                "title": form["title"],
                "route": form["name"].lower().replace(" ", "-"),
                "doc_type": form["name"],
                "module": module,
                "login_required": 1,
                "published": 1,
                "is_standard": 1,
                "web_form_fields": web_form_fields
            })
            web_form.insert()
            frappe.db.commit()
            print(f"Created Web Form {form['title']}")
        else:
            print(f"Web Form {form['title']} already exists")

if __name__ == "__main__":
    create_doctypes()
