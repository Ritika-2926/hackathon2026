def calculate_risk(attendance_rate, grade_avg):
    score = 0.6 * (1 - attendance_rate) + 0.4 * (1 - grade_avg)

    if score > 0.6:
        return score, "High"
    elif score > 0.3:
        return score, "Medium"
    return score, "Low"
