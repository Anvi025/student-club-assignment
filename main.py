studentlist = ["", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""]
studentskill=[[""],[""],[""],[""],[""],[""],[""],[""],[""],[""],[""],[""],[""],[""],[""],[""],[""],[""],[""],[""]]

for i in range(20):
    studentlist[i] = input(f"Enter the name of student {i + 1}: ")

print(studentlist)

print("Enter 1 for student with the specific skill and 0 for without in this order TECHNICAL, LEADERSHIP, VOLUNTEER, EXPERIENCED")
print("Example : 1101")
for i in range(20):
    studentskill[i]= input(f"Enter the skillset of student {studentlist[i]}: ")

print(studentskill)

technicals=[]
leaders=[]
volunteers=[]
experienced=[]

for i in range(20):
    t=studentskill[i]
    if t[0]=="1":
        technicals.append(studentlist[i])
    if t[1]=="1":
        leaders.append(studentlist[i])
    if t[2]=="1":
        volunteers.append(studentlist[i])
    if t[3]=="1":
        experienced.append(studentlist[i])

print("techanicals=",technicals)
print("leaders=",leaders)
print("volunteers=",volunteers)
print("experienced=",experienced)

print("""\n\n The five events are:
1. Coding Challenge
2. Robotics Exhibition
3. Hackathon
4. Tech Quiz
5. Innovation Expo
""")

codingt=[]
roboticst=[]
hackathont=[]
techquizt=[]
innovationt=[]

duono = int(input("Enter the number of duos that cannot be on the same team: "))

cannot = []

for i in range(duono):
    pair = input(
        "Enter two student numbers that cannot be on the same team "
        "(example: 12): "
    )
    cannot.append(pair)

cannots = [
    [
        studentlist[int(pair[0]) - 1],
        studentlist[int(pair[1]) - 1]
    ]
    for pair in cannot
]


def canjoin(student, team):
    for teammate in team:
        if [teammate, student] in cannots or [student, teammate] in cannots:
            return False
    return True

used = []

def teammaker(team):
    skill_groups = [technicals, leaders, volunteers, experienced]

    for group in skill_groups:
        for student in group :
            if student not in team and canjoin(student, team) and student not in used:
                team.append(student)
                used.append(student)
                break
    return team


team1 = []
team2 = []
team3 = []
team4 = []
team5 = []
team1 = teammaker(team1)
team2 = teammaker(team2)
team3 = teammaker(team3)
team4 = teammaker(team4)
team5 = teammaker(team5)

print("========================================================\n\t\tCOLLEGE CLUB EVENT TEAM ASSIGNMENT\n========================================================\nteam one = ", team1,"\nteam two= ", team2,"\nteam three = ", team3,"\nteam four = ", team4,"\nteam five = ",team5)

