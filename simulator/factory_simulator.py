import random

MACHINES = ["M-01", "M-02", "M-03"]

def generate_sensor_reading(machine_id: str | None = None, abnormal: bool = False) -> dict:
    machine_id = machine_id or random.choice(MACHINES)
    if abnormal:
        temperature = round(random.uniform(88, 102), 1)
        vibration = round(random.uniform(7.2, 11.0), 1)
        pressure = round(random.uniform(4.0, 10.8), 1)
    else:
        temperature = round(random.uniform(55, 78), 1)
        vibration = round(random.uniform(1.0, 5.5), 1)
        pressure = round(random.uniform(6.0, 9.0), 1)

    return {
        "machine_id": machine_id,
        "temperature_c": temperature,
        "vibration_mm_s": vibration,
        "pressure_bar": pressure,
    }