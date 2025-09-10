# import requests
import json



class School:
    def __init__(self, name , sclcls , marks):
        self.sclcls = sclcls
        self.marks = marks
        self.name = name
        
    
    def get_result(self):
        total_marks = 0
        for value in self.marks:
            total_marks = total_marks + value   
        return f"{self.name} ({self.sclcls})  ==  {total_marks / 5}%"

    def set_marks(self , new_values):
        for value in new_values:
            if value < 0:
                return f"You entered the wrong values check it again"
        self.marks = new_values   
        return f"Marks updated successfully to {self.marks}"
        


with open('data.json','r' ) as f:
    students = json.load(f)

students_dict = {}

for student in students:
    objname = student['name'].split(" ")[0]
    objname = School(student['name'] , student["sclcls"] , student["marks"])
    students_dict[student['name']] = objname 
    

# print("All Results:")
# for name, obj in students_dict.items():
#     print(obj.get_result())



def modify_marks(name,marks):
    students_dict[name].set_marks(marks)

def save_results(filename, students_dict):
    with open(filename, "w") as f:
        for name, obj in students_dict.items():
            f.write(obj.get_result() + "\n")


# Example usage
save_results("results.txt", students_dict)
print("Student results saved to results.txt")
