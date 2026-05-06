import csv
import os
import json

class FileManager:

    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            print()
            return True
        else:
            print(f"Error: {self.filename} not found. Please download the file from LMS.")
            return False

    def create_output_folder(self, folder="output"):
        print("Checking output folder...")
        if os.path.exists(folder):
            print(f"Output folder already exists: {folder}/")
        else:
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")

class DataLoader:

    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, encoding="utf-8") as f:
                reader = csv.DictReader(f)
                self.students = list(reader)
            print(f"Data loaded successfully: {len(self.students)} students")
        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found. Please check the filename.")
        except Exception as e:
            print(f"Unexpected error while loading file: {e}")
        return self.students

    def preview(self, n=5):
        print(f"First {n} rows:")
        print("-" * 30)
        for student in self.students[:n]:
            print(f"{student['student_id']} | {student['age']} | {student['gender']} | {student['country']} | GPA: {student['GPA']}")
        print("-" * 30)

class DataAnalyser:

    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        # Count students per country
        country_counts = {}

        for student in self.students:
            try:
                float(student['GPA'])
                float(student['class_attendance_percent'])
            except ValueError:
                print(f"Warning: could not convert value for student {student['student_id']} — skipping row.")
                continue

            country = student['country']
            if country in country_counts:
                country_counts[country] += 1
            else:
                country_counts[country] = 1

        # Sort countries from biggest to smallest
        sorted_countries = sorted(country_counts.items(), key=lambda x: x[1], reverse=True)
        top_3 = sorted_countries[:3]

        self.result = {
            "total_countries": len(country_counts),
            "top_3": [{"country": c, "count": n} for c, n in top_3],
            "all_countries": country_counts
        }
        return self.result

    def print_results(self):
        print("-" * 30)
        print("Country Analysis")
        print("-" * 30)
        print(f"Total countries : {self.result['total_countries']}")
        print("Top 3 Countries:")
        for rank, item in enumerate(self.result['top_3'], start=1):
            print(f"{rank}. {item['country']} : {item['count']}")
        print("-" * 30)

class ResultSaver:

    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, "w", encoding="utf-8") as f:
                json.dump(self.result, f, indent=4)
            print(f"Result saved to {self.output_path}")
        except Exception as e:
            print(f"Error saving file: {e}")

# Create FileManager and check files
fm = FileManager("students.csv")
if not fm.check_file():
    print("Stopping program.")
    exit()

fm.create_output_folder()

print()

# Create DataLoader, load and preview data
dl = DataLoader("students.csv")
dl.load()

print()

dl.preview()

print()

# Run analysis
analyser = DataAnalyser(dl.students)
analyser.analyse()
analyser.print_results()

print()

# Save result to JSON
saver = ResultSaver(analyser.result, "output/result.json")
saver.save_json()