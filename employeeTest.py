from floorplan import Floorplan
from employee import Employee
from debugLogger import log
from typing import List
import random
import string

TEST_SIZE = 10
ID_LENGTH = 6

def generateEmployeeID():
    characters = string.ascii_letters + string.digits # create a list of letters and digits
    return ''.join(random.choices(characters, k=ID_LENGTH))

def testEmployees():
    testFloorplan = Floorplan
    employees = list()
    positions = Floorplan.checkAllStaffing()
    # create test employees
    for pos in positions:
        print(f"-----{pos}-----")
        if len(employees) > 12:
            log(f"Test size too large: more employees than positions in store.")
            return 0
        for i in range(len(positions[pos]["unstaffed"])):
            employees.append(Employee(name=generateEmployeeID(), age=random.randint(16, 80)))
            employees[i].setSkillProficiency(skill=pos, prof=random.randint(1, 4))
    # assign employees to positions based on their skill
    for employee in employees:
        employee_skills = employee.getSkillProficiency()
        positions = Floorplan.checkAllStaffing()
        for pos in positions:
            if pos in employee_skills.keys():
                if positions[pos]["unstaffed"]:
                    Floorplan.assignEmployee(employee, pos)
    
    all_staffing = testFloorplan.checkAllStaffing()
    for position in all_staffing:
        log(f"-{position}")
        pos_staff = testFloorplan.getPosition(position)        
        for sub_pos in pos_staff:
            log(f"    |{sub_pos} staffed by {pos_staff[sub_pos].name}.")

def testSingle():
    testFloorplan = Floorplan
    jose = Employee(name="Jose", age=23)

    jose.setSkillProficiency(skill="table", prof=4)
    log(f"Checking Jose's skill assignmnet\n{jose.getSkillProficiency()}")
    cur_staff = testFloorplan.checkStaffing(position="table")
    log(f"Checking position staffing:\n{cur_staff}")
    testFloorplan.assignEmployee(employee=jose, position="table")
    new_staff = testFloorplan.checkStaffing(position="table")
    log(f"Checking position new staffing:\n{new_staff}")
    pos_staff = (testFloorplan.getPosition("table"))
    for key in pos_staff:
        log(f"Table {key} is staffed by {pos_staff[key].name}")