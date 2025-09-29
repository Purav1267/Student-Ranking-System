import sqlite3
conn = sqlite3.connect("candidates.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS candidates(
StudentID INTEGER PRIMARY KEY AUTOINCREMENT,
StudentName TEXT NOT NULL,
CollegeName TEXT NOT NULL,
Round1Marks FLOAT,
Round2Marks FLOAT,
Round3Marks FLOAT,
TechnicalRoundMarks FLOAT,
TotalMarks FLOAT,
Result TEXT,
Rank INT
 )""")


def get_valid_input(prompt, min_value,max_value):
    while True:
        try:
            val = float(input(prompt))
            if min_value <= val <= max_value:
                return val
            else:
                print(f"Value must be between {min_value} and {max_value}")
        except ValueError:
            print("Invalid input Enter a number.") 


StudentName = input("Enter Name (max 30 chars): ").strip()
while len(StudentName) > 30 :
    print("False. Please give me short name. Upto 30 chars.")
    StudentName = input("Enter Name (max 30 chars): ").strip()

CollegeName = input("Enter College Name (max 50 chars): ").strip()
while len(CollegeName) > 50 :
    print("False. Please give me short name. Upto 50 chars.")
    StudentName = input("Enter Name (max 50 chars): ").strip()

r1 = get_valid_input("Enter Round 1 Marks (0-10): ",0,10)
r2 = get_valid_input("Enter Round 2 Marks (0-10): ",0,10)
r3 = get_valid_input("Enter Round 3 Marks (0-10): ",0,10)
tech = get_valid_input("Enter Technical Round Marks (0-20): ",0,20)

total = r1 + r2 + r3 + tech
result = "Selected" if total >= 35 else "Rejected"

cursor.execute("INSERT INTO candidates(StudentName, CollegeName, Round1Marks, Round2Marks, Round3Marks, TechnicalRoundMarks, TotalMarks, Result) VALUES (?,?,?,?,?,?,?,?)",(StudentName,CollegeName,r1,r2,r3,tech,total,result))
conn.commit()

cursor.execute("SELECT StudentID, TotalMarks from candidates ORDER BY TotalMarks DESC")
rows = cursor.fetchall()

rank = 1
prev_score = None
for i,(sid,marks) in enumerate(rows,start=1):
    if prev_score is None or marks < prev_score:
        rank = i
    cursor.execute("UPDATE candidates SET Rank = ? WHERE StudentID = ?",(rank,sid))
    prev_score = marks
conn.commit()


print("\n Student List: ")
cursor.execute("SELECT StudentName, CollegeName, TotalMarks, Result,Rank FROM candidates ORDER BY Rank ASC")
for row in cursor.fetchall():
    print(row)
conn.close()