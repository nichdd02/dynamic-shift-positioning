from debugLogger import log

class Employee:
    SKILLS_LIST = ['grill', 'table', 'service', 'cash']
    PROFICIENCY = [1, 2, 3, 4]
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age
        self.skill_prof = {}
        self.saved_hours = {int: list}
        self.isAssigned = False
    def getSkillProficiency(self) -> dict[str, int] | int:
        return self.skill_prof
    
    def setHours(self, hours: list) -> bool:
        for hour in hours:
            if not type(hour) == "double":
                log(f"Input list containes type {type(hour)}: {hour}.")
                return False
        if (0.0 <= min(hours) < max(hours) <= 28.00):
            key = max(self.saved_hours.keys())
            self.saved_hours.update({key, hours})
            return True
        log("UNEXPECTED ERROR IN: setHours.")
        return False
    
    def setSkillProficiency(self,
                            skill: str, 
                            prof: int):
        if skill not in Employee.SKILLS_LIST:
            log(f"Not a valid skill.")
            return False
        #elif skill in self.skill_prof.keys():
        #    log(f"Skill {skill} already assign to {self.name}'s skill list.")
        #    return False
        elif prof not in Employee.PROFICIENCY:
            log(f"{prof} is not in range 1-4.")
            return False
        else:
            self.skill_prof[skill] = prof
            log(f"Prof {prof} in {skill} assigned to {self.name}")
            return True
        
    def remSkill(self, skill: str):
        if skill not in self.sills_list.keys:
            log(f"No skill found in empolyee skill list.")
            return False
        self.skills_prof.remove(skill)
        log(f"Skill {skill} removed to {self.name}.")
        return True
    
    def setAssigned(self):
        self.isAssigned = True
    def setUnassigned(self):
        self.isAssigned = False