student_data=[{"Name":"Ram","roll_no":20,"age":22,"Course":"Python"},
              {"Name":"Ravi","roll_no":19,"age":25,"Course":"Java"}]
print(student_data)
def new_entry(name,roll_no,age,Course):
    dict={"Name":name,"roll_no":roll_no,"age":age,"Course":Course}
    student_data.append(dict)
    print(student_data)
new_entry("Raju",21,23,"C++")

    