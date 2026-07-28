from database import Database

class Recommendation:

    def __init__(self):
        self.db = Database()

    def calculate_score(self, candidate):

        score = 0

        # Experience
        try:
            exp = int(candidate["experience"])
        except:
            exp = 0

        if exp >= 5:
            score += 30
        elif exp >= 3:
            score += 20
        elif exp >= 1:
            score += 10

        skills = candidate["skills"].lower()

        required = [
            "python",
            "sql",
            "mysql",
            "excel",
            "flask",
            "django"
        ]

        for skill in required:
            if skill in skills:
                score += 10


        education = candidate["education"].lower()

        if "m.tech" in education:
            score += 10

        elif "b.tech" in education:
            score += 8

        elif "bca" in education:
            score += 5

        return min(score,100)

    def recommend(self, score):

        if score >= 80:
            return "Highly Recommended"

        elif score >= 60:
            return "Recommended"

        elif score >= 40:
            return "Average"

        else:
            return "Not Recommended"

        