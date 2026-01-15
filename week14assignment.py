def build_class_roster(enrollment_data):
    a = [v for i in enrollment_data for v in i.values()]
    keys = a[::2]
    values = a[1::2]
    a_dict = dict(zip(keys,values))
    return a_dict
def verify_attendance(roster_dict, sign_in_ids):
    roster_dict = set(roster_dict)
    sign_in_ids = set(sign_in_ids)
    absent_students = roster_dict - sign_in_ids
    unregistered_students = sign_in_ids - roster_dict
    return [absent_students,unregistered_students]
def generate_absence_report(roster_dict, absent_ids):
    report = [f"ABSENT: {roster_dict[student_id]} (ID: {student_id})" for student_id in absent_ids]  
    report.sort()
    return report

enrollment = [
    {'student_id': 501, 'full_name': "Sam Porter"},
    {'student_id': 502, 'full_name': "Fragile Express"},
    {'student_id': 503, 'full_name': "Die Hardman"}
]
signed_in = [501, 503, 999]
roster = build_class_roster(enrollment)
absent, unregistered = verify_attendance(roster, signed_in)
report = generate_absence_report(roster, absent)
print("Absent IDs:", absent)
print("Unregistered IDs:", unregistered)
print("Report:", report)