import pdfplumber
import docx
import re
class ResumeParser:

    def __init__(self, file_path):
        self.file_path = file_path

    def extract_pdf_text(self):

        text = ""

        with pdfplumber.open(self.file_path) as pdf:

            for page in pdf.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        return text

    def extract_docx_text(self):

        doc = docx.Document(self.file_path)

        text = ""

        for para in doc.paragraphs:
            text += para.text + "\n"

        return text

    def extract_text(self):

        if self.file_path.endswith(".pdf"):
            return self.extract_pdf_text()

        elif self.file_path.endswith(".docx"):
            return self.extract_docx_text()

        else:
            return ""

    def extract_email(self, text):

        match = re.search(
            r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
            text
        )

        if match:
            return match.group()

        return ""

    def extract_phone(self, text):

        match = re.search(
            r"(\+91[- ]?)?[6-9]\d{9}",
            text
        )

        if match:
            return match.group()

        return ""

    def extract_name(self, text):

        lines = text.split("\n")

        for line in lines:

            line = line.strip()

            if len(line) > 2:
                return line

        return ""

    def extract_skills(self, text):

        skills_list = [

            "Python",
            "Java",
            "SQL",
            "HTML",
            "CSS",
            "JavaScript",
            "C",
            "C++",
            "Machine Learning",
            "Data Analysis",
            "Pandas",
            "NumPy",
            "Flask",
            "Django",
            "MySQL",
            "Excel",
            "Tableau",
            "Power BI",
            "Git"

        ]

        found = []

        text = text.lower()

        for skill in skills_list:

            if skill.lower() in text:
                found.append(skill)

        return ", ".join(found)


    def extract_experience(self, text):

        match = re.search(
            r"(\d+)\+?\s*(years|year)",
            text,
            re.IGNORECASE
        )

        if match:
            return match.group()

        return "Fresher"


    def extract_education(self, text):

        education_keywords = [

            "B.Tech",
            "B.E",
            "M.Tech",
            "MCA",
            "MBA",
            "B.Sc",
            "M.Sc",
            "BCA"

        ]

        for edu in education_keywords:

            if edu.lower() in text.lower():
                return edu

        return ""

    


    