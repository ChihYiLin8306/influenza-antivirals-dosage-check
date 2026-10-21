

from influenza_medication_dosage import (
    oseltamivir_dosage,
    zanamivir_dosage,
    peramivir_dosage,
    baloxavir_dosage,
)


oseltamivir_cases = {
    (0, 4, 'treatment', None, 'none', 'normal'):
        ('oseltamivir is not indicated for infants '
         'younger than 1 month.', '1'),
    (2, 6, 'prevention', None, 'none', 'normal'):
        ('If a child is younger than 3 months old, '
         'use of oseltamivir for chemoprophylaxis is not recommended '
         'unless the situation is judged critical '
         'due to limited data in this age group.', '3'),
    (3, 6.0, 'prevention', None, 'none', 'normal'):
        ('oseltamivir 18.0mg, QD, 10days', '1,5'),
    (1, 4.5, 'treatment', None, 'none', 'normal'):
        ('oseltamivir 13.5mg, BID, 5days', '1,5'),
    (11, 9, 'treatment', None, 'none', 'normal'):
        ('oseltamivir 27mg, BID, 5days', '1,5'),
    (1*12, 9.8, 'treatment', None, 'none', 'normal'):
        ('oseltamivir 30mg, BID, 5days', '1,5'),
    (3*12, 15, 'treatment', None, 'none', 'normal'):
        ('oseltamivir 30mg, BID, 5days', '1,5'),
    (3*12, 15.1, 'treatment', None, 'none', 'normal'):
        ('oseltamivir 45mg, BID, 5days', '1,5'),
    (7*12, 23, 'treatment', None, 'none', 'normal'):
        ('oseltamivir 45mg, BID, 5days', '1,5'),
    (7*12, 23.1, 'treatment', None, 'none', 'normal'):
        ('oseltamivir 60mg, BID, 5days', '1,5'),
    (12*12, 40, 'treatment', None, 'none', 'normal'):
        ('oseltamivir 60mg, BID, 5days', '1,5'),
    (12*12, 40.1, 'treatment', None, 'none', 'normal'):
        ('oseltamivir 75mg, BID, 5days', '1,5'),
    (12*12, 40.1, 'prevention', None, 'none', 'normal'):
        ('oseltamivir 75mg, QD, 10days', '1,5'),
    (12*12, 40, 'treatment', None, 'none', 'severe'):
        ('oseltamivir: safety and pharmacokinetics have not been studied in '
         'patients with severe hepatic impairment.', '5'),
    (12*12, 40, 'treatment', None, 'none', 'moderate'):
        ('oseltamivir 60mg, BID, 5days', '1,5'),
    (12*12+11, 40, 'treatment', 50, 'none', 'normal'):
        ('oseltamivir: clinical data are insufficient to recommend dosage for'
         ' infants and children (12 years or younger) '
         'with renal impairment.', '5'),
    (10*12, 30, 'treatment', None, 'hemodialysis', 'normal'):
        ('oseltamivir: clinical data are insufficient to recommend dosage for'
         ' infants and children (12 years or younger) '
         'with renal impairment.', '5'),
    (13*12, 50, 'treatment', 40, 'none', 'normal'):
        ('oseltamivir 30mg, BID, 5days', '5'),
    (14*12, 50, 'treatment', 60.1, 'none', 'normal'):
        ('oseltamivir 75mg, BID, 5days', '1,5'),
    (14*12, 50, 'prevention', 60, 'none', 'normal'):
        ('oseltamivir 30mg, QD, 10days', '5'),
    (14*12, 50, 'treatment', 30.1, 'none', 'normal'):
        ('oseltamivir 30mg, BID, 5days', '5'),
    (14*12, 50, 'prevention', 30.1, 'none', 'normal'):
        ('oseltamivir 30mg, QD, 10days', '5'),
    (14*12, 50, 'treatment', 30, 'none', 'normal'):
        ('oseltamivir 30mg, QD, 5days', '5'),
    (14*12, 50, 'treatment', 10.1, 'none', 'normal'):
        ('oseltamivir 30mg, QD, 5days', '5'),
    (14*12, 50, 'prevention', 10.1, 'none', 'normal'):
        ('oseltamivir 30mg, QOD, 10days', '5'),
    (14*12, 50, 'treatment', 10, 'none', 'normal'):
        ('oseltamivir not recommended (no data available).', '5'),
    (14*12, 50, 'prevention', 10, 'none', 'normal'):
        ('oseltamivir not recommended (no data available).', '5'),
    (14*12, 50, 'treatment', 10, 'hemodialysis', 'normal'):
        ('oseltamivir 30mg after each hemodialysis session, 5days', '5'),
    (14*12, 50, 'prevention', 10, 'hemodialysis', 'normal'):
        ('oseltamivir 30mg after every second hemodialysis session, 10days',
         '5'),
    (14*12, 50, 'treatment', 10, 'peritoneal dialysis', 'normal'):
        ('oseltamivir 30mg, once', '5'),
    (14*12, 50, 'prevention', 10, 'peritoneal dialysis', 'normal'):
        ('oseltamivir 30mg, QW', '5'),
    (14*12, 50, 'treatment', 20, 'none', 'severe'):
        ('oseltamivir: safety and pharmacokinetics have not been studied in '
         'patients with severe hepatic impairment.', '5')
}


zanamivir_cases = {
    (4*12+11, 16.8, 'prevention', 90, 'none', 'normal'):
        ('zanamivir is not indicated for children younger than 5 years.', '1'),
    (5*12, 18.3, 'prevention', None, 'hemodialysis', 'normal'):
        ('zanamivir: no data available for patients on dialysis.', '6'),
    (5*12, 18.3, 'prevention', None, 'peritoneal dialysis', 'normal'):
        ('zanamivir: no data available for patients on dialysis.', '6'),
    (5*12, 18.3, 'treatment', None, 'none', 'normal'):
        ('zanamivir 10mg, BID, 5days', '1'),
    (5*12, 18.3, 'prevention', None, 'none', 'normal'):
        ('zanamivir 10mg, QD, 10days', '1,7'),
    (5*12, 18.3, 'treatment', 10, 'none', 'normal'):
        ('zanamivir 10mg, BID, 5days, no dose adjustment needed for '
         'renal or hepatic impairment.', '1,7'),
    (5*12, 18.3, 'treatment', None, 'none', 'severe'):
        ('zanamivir 10mg, BID, 5days, no dose adjustment needed for '
         'renal or hepatic impairment.', '1,7'),
    (5*12, 18.3, 'prevention', 10, 'none', 'normal'):
        ('zanamivir 10mg, QD, 10days, no dose adjustment needed for '
         'renal or hepatic impairment.', '1,7'),
}


peramivir_cases = {
    (0, 4, 'treatment', None, 'none', 'normal'):
        ('peramivir is not indicated for infants younger than 1 month.', '1'),
    (1, 4.5, 'prevention', None, 'none', 'normal'):
        ('peramivir: efficacy and safety for prophylaxis '
         'have not been established.', '1,2'),
    (1, 4.5, 'treatment', None, 'none', 'mild'):
        ('peramivir: pharmacokinetics in patients with '
         'hepatic impairment have not been established.', '2'),
    (1, 4.5, 'treatment', 90, 'none', 'normal'):
        ('peramivir 45.0mg, single IV infusion '
         'over at least 15 minutes.', '2'),
    (17*12+11, 65, 'treatment', None, 'none', 'normal'):
        ('peramivir 600mg, single IV infusion '
         'over at least 15 minutes.', '2'),
    (17*12+11, 59.9, 'treatment', None, 'none', 'normal'):
        ('peramivir 599.0mg, single IV infusion '
         'over at least 15 minutes.', '2'),
    (18*12, 58.9, 'treatment', None, 'none', 'normal'):
        ('peramivir 300mg (up to 600mg), single IV infusion '
         'over at least 15 minutes.', '2'),
    (18*12, 58.9, 'treatment', 50, 'none', 'normal'):
        ('peramivir 300mg (up to 600mg), single IV infusion '
         'over at least 15 minutes.', '2'),
    (17*12+11, 58.9, 'treatment', 49.9, 'none', 'normal'):
        ('peramivir: no clinical experience in pediatric patients with '
         'renal impairment. The label does not define the pediatric age range;'
         ' this tool uses < 18 years per '
         'the Pediatric Infectious Diseases Society of Taiwan.', '1,2'),
    (18*12, 58.9, 'treatment', None, 'peritoneal dialysis', 'normal'):
        ('peramivir: no data available for patients on '
         'peritoneal dialysis.', '2'),
    (18*12, 58.9, 'treatment', None, 'hemodialysis', 'normal'):
        ('peramivir: for hemodialysis patients, '
         'administer after dialysis and adjust dose by renal function. '
         'Please enter CrCl.', '2,3'),
    (18*12, 58.9, 'treatment', 49.9, 'none', 'normal'):
        ('peramivir 100mg, single IV infusion '
         'over at least 15 minutes.', '2'),
    (18*12, 58.9, 'treatment', 30, 'none', 'normal'):
        ('peramivir 100mg, single IV infusion over at least 15 minutes.', '2'),
    (18*12, 58.9, 'treatment', 29.9, 'none', 'normal'):
        ('peramivir 50mg, single IV infusion over at least 15 minutes.', '2'),
    (18*12, 58.9, 'treatment', 10, 'none', 'normal'):
        ('peramivir 50mg, single IV infusion over at least 15 minutes.', '2'),
    (18*12, 58.9, 'treatment', 9.9, 'none', 'normal'):
        ('peramivir: CrCl < 10, adjust dose with caution '
         '(no specific dose in the package insert).', '2'),
    # unlikely in practice, but the tool still accepts this input
    (18*12, 58.9, 'treatment', 50, 'hemodialysis', 'normal'):
        ('peramivir 300mg, single IV infusion over at least 15 minutes. '
         'Administer after hemodialysis.', '2,3'),
    (18*12, 58.9, 'treatment', 10, 'hemodialysis', 'normal'):
        ('peramivir 50mg, single IV infusion over at least 15 minutes. '
         'Administer after hemodialysis.', '2,3'),
    (18*12, 58.9, 'treatment', 9.9, 'hemodialysis', 'normal'):
        ('peramivir: CrCl < 10, adjust dose with caution '
         '(no specific dose in the package insert). '
         'Administer after hemodialysis.', '2,3')
}


baloxavir_cases = {
    (4*12+11, 15.5, 'treatment', None, 'none', 'normal'):
        ('baloxavir is not indicated for children '
         'younger than 5 years.', '1'),
    (5*12, 18.3, 'treatment', 29.9, 'none', 'normal'):
        ('baloxavir: no data available for CrCl < 30, dialysis, '
         'or severe hepatic impairment.', '4,6'),
    (5*12, 18.3, 'treatment', 30, 'none', 'normal'):
        ('baloxavir 20mg, once. Avoid co-administration with '
         'dairy products, calcium-fortified beverages, laxatives, antacids, '
         'or oral supplements containing calcium, iron, magnesium, '
         'selenium, or zinc.', '1,4'),
    (5*12, 18.3, 'treatment', None, 'hemodialysis', 'normal'):
        ('baloxavir: no data available for CrCl < 30, dialysis, '
         'or severe hepatic impairment.', '4,6'),
    (5*12, 18.3, 'treatment', None, 'peritoneal dialysis', 'normal'):
        ('baloxavir: no data available for CrCl < 30, dialysis, '
         'or severe hepatic impairment.', '4,6'),
    (5*12, 18.3, 'treatment', None, 'none', 'severe'):
        ('baloxavir: no data available for CrCl < 30, dialysis, '
         'or severe hepatic impairment.', '4,6'),
    (5*12, 18.3, 'treatment', None, 'none', 'moderate'):
        ('baloxavir 20mg, once. Avoid co-administration with '
         'dairy products, calcium-fortified beverages, laxatives, antacids, '
         'or oral supplements containing calcium, iron, magnesium, '
         'selenium, or zinc.', '1,4'),
    (5*12, 19.9, 'treatment', None, 'none', 'normal'):
        ('baloxavir 20mg, once. Avoid co-administration with '
         'dairy products, calcium-fortified beverages, laxatives, antacids, '
         'or oral supplements containing calcium, iron, magnesium, '
         'selenium, or zinc.', '1,4'),
    (5*12, 20, 'treatment', 90, 'none', 'normal'):
        ('baloxavir 40mg, once. Avoid co-administration with '
         'dairy products, calcium-fortified beverages, laxatives, antacids, '
         'or oral supplements containing calcium, iron, magnesium, '
         'selenium, or zinc.', '4'),
    (17*12, 79.9, 'treatment', 90, 'none', 'normal'):
        ('baloxavir 40mg, once. Avoid co-administration with '
         'dairy products, calcium-fortified beverages, laxatives, antacids, '
         'or oral supplements containing calcium, iron, magnesium, '
         'selenium, or zinc.', '4'),
    (17*12, 80, 'prevention', 90, 'none', 'normal'):
        ('baloxavir 80mg, once. Avoid co-administration with '
         'dairy products, calcium-fortified beverages, laxatives, antacids, '
         'or oral supplements containing calcium, iron, magnesium, '
         'selenium, or zinc.', '4')
}


def check_cases(name, cases, dosage_function):
    """Check every case for each medication, and print the result."""
    for patient, expected in cases.items():
        age_months, weight, goal, crcl, dialysis, hepatic = patient
        expected_dosage, expected_ref = expected
        result = dosage_function(age_months, weight, goal, crcl,
                                 dialysis, hepatic)
        assert result == (expected_dosage, expected_ref), (
            f'{name} {age_months // 12}y {age_months % 12}m, {weight}kg, '
            f'{goal}, CrCl: {crcl}, dialysis: {dialysis}, '
            f'hepatic function: {hepatic}'
            f'| expected: {expected_dosage}, ref{expected_ref}.'
            f'| got: {result}')
    print(f'{name} passed ({len(cases)} cases)')


check_cases('oseltamivir', oseltamivir_cases, oseltamivir_dosage)
check_cases('zanamivir', zanamivir_cases, zanamivir_dosage)
check_cases('peramivir', peramivir_cases, peramivir_dosage)
check_cases('baloxavir', baloxavir_cases, baloxavir_dosage)

total = (len(oseltamivir_cases) + len(zanamivir_cases)
         + len(peramivir_cases) + len(baloxavir_cases))
print(f'All {total} cases passed')
