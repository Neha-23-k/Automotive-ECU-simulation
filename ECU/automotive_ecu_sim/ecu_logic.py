from state_manager import ECUState

def ecu_decision(temp):
    if temp < 90:
        return ECUState.NORMAL, "Fan OFF"
    elif 90 <= temp <= 105:
        return ECUState.NORMAL, "Fan ON"
    elif 105 < temp <= 115:
        return ECUState.WARNING, "Overheat Warning"
    else:
        return ECUState.LIMP_MODE, "Limp Mode Activated"
