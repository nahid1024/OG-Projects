

def gradingStudents(grades):

    output=""
    get_next_five=[x for x in range(grades,grades+5) if x%5==0]
    if grades>33:
        if get_next_five[0]-grades<3:
            return get_next_five[0]
        else:
            return grades
    else:
        return grades
    

#print(gradingStudents(input()))
grades = []
for _ in range(4):
    grades_item = int(input().strip())
    grades.append(grades_item)
print(grades)