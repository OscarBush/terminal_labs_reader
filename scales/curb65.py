import re

curb_65_criteria = {
    "mental_status": [
        "adecuado", "desorientado", "inconsciente"],
    "age": {
        "cut_off_point": 65, 
        "units": "years",
        "positive" : "equal or more than",
        },
    "blood_pressure" : {
        "systolic": {
            "cut_off_point": 90, 
            "units": "mmhg",
            "positive" : "equal or less than",}, 
        "diastolic": {
            "cut_off_point": 60, 
            "units": "mmhg",
            "positive" : "equal or less than",}
        },
    "breaths": {
        "cut_off_point": 30, 
        "units": "breaths per minute",
        "positive" : "equal or more than",
        },
    "urea": {
        "unit_type_1": 
            {"cut_off_point": 7, 
             "units": "mmol/l",
             "positive" : "equal or more than",},
        "unit_type_2":
            {"cut_off_point": 42, 
             "units": "mg/dl",
             "positive" : "equal or more than",}}
}          

def number_validator(number: str | int | float) -> bool:
    if number is None or isinstance(number, bool):
        return False
    
    if not isinstance(number, (int, float)):
        try:
            float(number)
            return True
        except ValueError:
            return False
    return True

def blood_pressure_validator(text_bp: str) -> tuple[int, int] | bool:
    pattern = r"^\s*(\d{2,3})\s*[/\-\s]\s*(\d{2,3})\s*$"
    
    try:
        match_bp = re.match(pattern, text_bp) 
        if match_bp:
            systolic = int(match_bp.group(1))
            diastolic = int(match_bp.group(2))
            return (systolic, diastolic)
    except TypeError:
        return False
    return False

def mental_status_fetcher() -> str:
    while True:
        
        mental_status_input = input("Elige el estado mental del paciente: Adecuado, desorientado, inconsciente:\n")
        mental_status_input = mental_status_input.strip().lower()            
        if mental_status_input in ["adecuado", "desorientado", "inconsciente"]:
            return mental_status_input

        print("Escribe una opción válida")
        continue

def age_fetcher() -> float:
    while True:
        
        age_input = input("Escribe la edad del paciente en años:\n")
        if number_validator(age_input.strip()):
            return float(age_input)
        
        print("Escribe una edad válida en años")
        continue
    
def blood_pressure_fetcher() -> tuple[int, int]:
    while True:        
        try:
            blood_pressure_input = input("Escribe la tensión arterial del paciente p. ej 120/80:\n")        
            bp_value = blood_pressure_validator(blood_pressure_input)
            if bp_value:
                return bp_value
        
            print("Escribe una presión arterial válida")
            continue
        except TypeError:
            print("Escribe una presión arterial válida")
            continue

def breath_fetcher() -> float:
    while True:
        
        breath_input = input("Escribe la frecuencia respiratoria del paciente:\n")
        if number_validator(breath_input.strip()):
            return float(breath_input)
        
        print("Escribe una frecuencia respiratoria válida")
        continue
    
def unit_selector() -> str:
    while True:
        
        print("Elige las unidades en las que se reporta la urea del paciente:\n")
        print("Opción 1: 'mmol/l' --- Opción 2: 'mg/dl'\n")
        unit_input = input("Escribe 1 o 2 para elegir:\n")
        unit_input = unit_input.strip() 
        if unit_input in ["1", "2"]:
            if unit_input == "1":
                return "mmol/l"
            if unit_input == "2":
                return "mg/dl"

        print("Escribe una opción válida")
        continue

def urea_fetcher() -> float:
    while True:
        
        urea_input = input("Escribe la urea del paciente p.ej 10:\n")
        if number_validator(urea_input.strip()):
            return float(urea_input)
        
        print("Escribe una cantidad válida")
        continue    

def dict_values() -> dict:
    data = {}
    data.setdefault("mental_status", mental_status_fetcher())
    data.setdefault("age", age_fetcher())
    sys_bp, dias_bp = blood_pressure_fetcher()
    data.setdefault("systolic_pressure", sys_bp)
    data.setdefault("diastolic_pressure", dias_bp)
    data.setdefault("breaths", breath_fetcher())
    data.setdefault("urea", [urea_fetcher(), unit_selector()])
    return data

def curb_65_score(data: dict) -> int:
    total = 0
    if data["mental_status"] in ["desorientado", "inconsciente"]:
        total += 1
    
    if data["age"] >= 65:
        total += 1
    
    if data["systolic_pressure"] <= 90 or data["diastolic_pressure"] <= 60:
        total += 1
        
    if data["breaths"] >= 30:
        total += 1
    
    if data["urea"][1] == "mmol/l" and data["urea"][0] >= 7:
        total += 1
    
    if data["urea"][1] == "mg/dl" and data["urea"][0] >= 42:
        total += 1
    
    return total
