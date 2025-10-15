from debugLogger import log
from employee import Employee

class Floorplan():
    TABLE = {
        "initiate1": 0,
        "assemble1": 0, 
        "initiate2": 0, 
        "assemble2": 0,
    }
    GRILL = {
        "grill": 0,
        "fried": 0,
    }
    SERVICE = {
        "present": 0,
        "dtrun": 0,
        "fcrun": 0,
        "specialty": 0,
    }
    CASH = {
        "cashier1": 0,
        "cashier2": 0,
    }
    POSITIONS = {
        "table": TABLE,
        "grill": GRILL,
        "service": SERVICE,
        "cash": CASH,
    }
    SUB_STATIONS = TABLE|GRILL|SERVICE|CASH
    employee_list =[]
    def __init__(self):
        pass
        #self.employee_list = []

    def isValidPosition(position: str) -> int:
        if position not in (Floorplan.SUB_STATIONS.values() or Floorplan.POSITIONS):
            log(f"Position {position} is not valid.")
            return False
        return True

    def checkStaffing(position: str) -> dict[str, list] | int:
        if not Floorplan.isValidPosition(position):
            return False
        
        staffing = {
            "staffed": [],
            "unstaffed": [],
        }

        for key, value in Floorplan.POSITIONS[position].items():
            if value != 0: staffing["staffed"].append(key)
            if value == 0: staffing["unstaffed"].append(key)
        return staffing
    
    def checkAllStaffing() -> dict[str, dict] | int:
        allStaffing = dict()
        for position in Floorplan.POSITIONS.keys():
            allStaffing[position] = Floorplan.checkStaffing(position)
        return allStaffing
    
    def getPosition(position: str) -> dict[str, Employee | int]:
        if not Floorplan.isValidPosition(position):
            return False
        staffing = Floorplan.checkStaffing(position=position)
        staff = {}
        for value in staffing["staffed"]:
            staff[value] = Floorplan.POSITIONS[position][value]
        return staff
    
    def addEmployee(employee:Employee):
        Floorplan.employee_list.append(employee)
        
    def assignEmployee(employee:Employee, position: str) -> int:
        if not Floorplan.isValidPosition(position):
            return False
        elif not Floorplan.checkStaffing(position)["unstaffed"]:
            log(f"Position {position} is already fully staffed.")
            return False
        
        staffing = Floorplan.POSITIONS[position]
        for key in staffing:
            if staffing[key] == 0: 
                staffing[key] = employee
                log(f"Employee {employee.name} assigned to postion {position}:{key}.")
                Floorplan.POSITIONS[position]=staffing
                employee.setAssigned()
                return True
        return False

    def unassignEmployee(employee:Employee, position: str) -> int:
        if not Floorplan.isValidPosition(position):
            return False
        elif employee not in Floorplan.checkStaffing["staffed"].keys():
            log(f"Employee {employee.name} was not found to be assigned to position {position}.")
            return False
        
        unstaffing = Floorplan.POSITIONS[position]
        for key in unstaffing:
            if unstaffing[key] == employee:
                unstaffing[key] = 0
                return True
            
        log(f"Unexpected Error Ocurred.")
        return False
        