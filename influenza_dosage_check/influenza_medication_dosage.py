

def oseltamivir_base_dosage(age_months, weight, goal):
    """Return oseltamivir dosage by age, weight, and goal.

    Renal/hepatic check will be applied in oseltamivir_dosage.
    """
    if age_months < 1:
        return ('oseltamivir is not indicated for '
                'infants younger than 1 month.', '1')
    if (age_months < 3) and goal == 'prevention':
        return ('If a child is younger than 3 months old, '
                'use of oseltamivir for chemoprophylaxis is not recommended '
                'unless the situation is judged critical '
                'due to limited data in this age group.', '3')
    if 1 <= age_months < 12:
        return round(weight * 3, 1), '1,5'
    if age_months >= 12:
        if weight <= 15:
            return 30, '1,5'
        elif 15 < weight <= 23:
            return 45, '1,5'
        elif 23 < weight <= 40:
            return 60, '1,5'
        else:
            return 75, '1,5'


oseltamivir_renal = {
    ('>30-60', 'treatment'): '30mg, BID, 5days',
    ('>30-60', 'prevention'): '30mg, QD, 10days',
    ('>10-30', 'treatment'): '30mg, QD, 5days',
    ('>10-30', 'prevention'): '30mg, QOD, 10days',
    ('<= 10', 'treatment'): 'not recommended (no data available).',
    ('<= 10', 'prevention'): 'not recommended (no data available).',
    ('hemodialysis', 'treatment'): ('30mg after each hemodialysis session, '
                                    '5days'),
    ('hemodialysis', 'prevention'): ('30mg after every '
                                     'second hemodialysis session, 10days'),
    ('peritoneal dialysis', 'treatment'): '30mg, once',
    ('peritoneal dialysis', 'prevention'): '30mg, QW'
}


def oseltamivir_renal_group(crcl, dialysis):
    """Convert CrCl and dialysis into an oseltamivir group."""
    if dialysis != 'none':
        return dialysis
    if crcl is None or crcl > 60:
        return '>60'
    if 30 < crcl <= 60:
        return '>30-60'
    if 10 < crcl <= 30:
        return '>10-30'
    if crcl <= 10:
        return '<= 10'


def frequency_and_duration(goal):
    """Return frequency and duration based on goals."""
    if goal == 'treatment':
        return 'BID', 5
    if goal == 'prevention':
        return 'QD', 10


def oseltamivir_dosage(age_months, weight, goal, crcl, dialysis, hepatic):
    """Return oseltamivir dosage and reference number."""
    renal = oseltamivir_renal_group(crcl, dialysis)
    dose, reference = oseltamivir_base_dosage(age_months, weight, goal)
    if isinstance(dose, str):
        return dose, reference
    if hepatic == 'severe':
        return ('oseltamivir: safety and pharmacokinetics have not been '
                'studied in patients with severe hepatic impairment.', '5')
    if (age_months < 13*12) and (renal != '>60'):
        return ('oseltamivir: clinical data are insufficient to '
                'recommend dosage for infants and children '
                '(12 years or younger) with renal impairment.', '5')
    if (age_months >= 13*12) and (renal != '>60'):
        return f'oseltamivir {oseltamivir_renal[(renal, goal)]}', '5'
    times, days = frequency_and_duration(goal)
    return f'oseltamivir {dose}mg, {times}, {days}days', reference


def zanamivir_dosage(age_months, weight, goal, crcl, dialysis, hepatic):
    """Return zanamivir dosage and reference number.

    Weight does not affect dosage.
    """
    if age_months < 5*12:
        return ('zanamivir is not indicated for children '
                'younger than 5 years.', '1')
    if dialysis != 'none':
        return 'zanamivir: no data available for patients on dialysis.', '6'
    if goal == 'treatment':
        dosage, reference = 'zanamivir 10mg, BID, 5days', '1'
    if goal == 'prevention':
        dosage, reference = 'zanamivir 10mg, QD, 10days', '1,7'
    # no renal cut-off values in Relenza package insert
    if (crcl is not None) or (hepatic != 'normal'):
        dosage += (', no dose adjustment needed '
                   'for renal or hepatic impairment.')
        if '7' not in reference:
            reference += ',7'
    return dosage, reference


def peramivir_dosage(age_months, weight, goal, crcl, dialysis, hepatic):
    """Return peramivir dosage and reference number."""
    if age_months < 1:
        return ('peramivir is not indicated for infants '
                'younger than 1 month.', '1')
    if goal == 'prevention':
        return ('peramivir: efficacy and safety for prophylaxis '
                'have not been established.', '1,2')
    if hepatic != 'normal':
        return ('peramivir: pharmacokinetics in patients with '
                'hepatic impairment have not been established.', '2')
    renal_function_ok = (crcl is None or crcl >= 50) and (dialysis == 'none')
    infusion_note = 'single IV infusion over at least 15 minutes'
    if renal_function_ok:
        if age_months < 18*12:
            return (f'peramivir {min(round(weight * 10, 1), 600)}mg, '
                    f'{infusion_note}.', '2')
        if age_months >= 18*12:
            return ('peramivir 300mg (up to 600mg), '
                    f'{infusion_note}.', '2')
    if age_months < 18*12:
        return ('peramivir: no clinical experience in pediatric patients '
                'with renal impairment. '
                'The label does not define the pediatric age range; '
                'this tool uses < 18 years per '
                'the Pediatric Infectious Diseases Society of Taiwan.', '1,2')
    if dialysis == 'peritoneal dialysis':
        return ('peramivir: no data available for patients on '
                'peritoneal dialysis.', '2')
    hd_note = ''
    reference = '2'
    if dialysis == 'hemodialysis':
        hd_note += ' Administer after hemodialysis.'
        reference = '2,3'
    if crcl is None:
        return ('peramivir: for hemodialysis patients, administer '
                'after dialysis and adjust dose by renal function. '
                'Please enter CrCl.', reference)
    if crcl >= 50:
        return (f'peramivir 300mg, {infusion_note}.{hd_note}', reference)
    if 30 <= crcl < 50:
        return (f'peramivir 100mg, {infusion_note}.{hd_note}', reference)
    if 10 <= crcl < 30:
        return (f'peramivir 50mg, {infusion_note}.{hd_note}', reference)
    if crcl < 10:
        return ('peramivir: CrCl < 10, adjust dose with caution '
                '(no specific dose in the package insert).'
                f'{hd_note}', reference)


def baloxavir_dosage(age_months, weight, goal, crcl, dialysis, hepatic):
    """Return baloxavir dosage and reference number.

    Goal does not affect dosage.
    """
    note = ('Avoid co-administration with dairy products, '
            'calcium-fortified beverages, '
            'laxatives, antacids, or oral supplements containing '
            'calcium, iron, magnesium, selenium, or zinc.')
    if (age_months < 5*12):
        return ('baloxavir is not indicated for children '
                'younger than 5 years.', '1')
    if ((crcl is not None) and (crcl < 30)
            or dialysis != 'none'
            or hepatic == 'severe'):
        return ('baloxavir: no data available for CrCl < 30, dialysis, '
                'or severe hepatic impairment.', '4,6')
    if weight < 20:
        return f'baloxavir 20mg, once. {note}', '1,4'
    if 20 <= weight < 80:
        return f'baloxavir 40mg, once. {note}', '4'
    if weight >= 80:
        return f'baloxavir 80mg, once. {note}', '4'


reference_list = [
    ('Pediatric Infectious Diseases Society of Taiwan: '
     'Recommendations for the use of antiviral treatment of '
     'anti-influenza agents in children (3rd revision, Aug 25, 2024)'),
    'RAPIACTA (peramivir) Taiwan package insert (Mar 2025)',
    ('CDC: Influenza Antiviral Medications: '
     'Summary for Clinicians (Mar 10, 2026)'),
    'XOFLUZA (baloxavir marboxil) Taiwan package insert (Mar 2025)',
    'TAMIFLU (oseltamivir) Taiwan package insert (Jun 2019)',
    'Drugs.com',
    'RELENZA (zanamivir) Taiwan package insert (Oct 13, 2017)',
]
