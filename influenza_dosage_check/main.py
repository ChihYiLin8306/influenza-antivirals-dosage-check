

from influenza_medication_dosage import (
    oseltamivir_dosage,
    zanamivir_dosage,
    peramivir_dosage,
    baloxavir_dosage,
    reference_list
)


def type_number(prompt, allow_blank=False, blank_value=None,
                minimum=0, maximum=None):
    """Ask for a number (re-ask if it is not a number or out of range)."""
    while True:
        patient_info = input(prompt)
        if patient_info == '' and allow_blank:
            return blank_value
        try:
            value = float(patient_info)
        except ValueError:
            print('Please enter a number.')
            continue
        if value < minimum or (maximum is not None and value > maximum):
            print('Value out of range, please try again.')
            continue
        return value


def choose(title, options):
    """Show a numbered menu, and return the chosen option."""
    print(title)
    for number, name in options.items():
        print(f'{number}. {name}')
    while True:
        answer = input('Enter option number: ')
        if answer in options:
            return options[answer]
        print('Invalid option, please try again.')


# input data
years = int(type_number('Age (years): '))
months = int(type_number('Age (months, 0-11; '
                         'press Enter if under 1 month or unknown): ',
                         allow_blank=True, blank_value=0, maximum=11))
weight = type_number('Weight (kg): ', minimum=0.1)
crcl = type_number('CrCl (mL/min) '
                   '(press Enter if unknown; '
                   'no renal dose adjustment will be applied): ',
                   allow_blank=True)
age_months = years * 12 + months
dialysis = choose('Dialysis:',
                  {'1': 'none', '2': 'hemodialysis',
                   '3': 'peritoneal dialysis'})
hepatic = choose('Hepatic function (Child-Pugh):',
                 {'1': 'normal', '2': 'mild', '3': 'moderate', '4': 'severe'})
goal = choose('goal:', {'1': 'treatment', '2': 'prevention'})


# calculate and print dosage for each medication
results = [
    oseltamivir_dosage(age_months, weight, goal, crcl, dialysis, hepatic),
    zanamivir_dosage(age_months, weight, goal, crcl, dialysis, hepatic),
    peramivir_dosage(age_months, weight, goal, crcl, dialysis, hepatic),
    baloxavir_dosage(age_months, weight, goal, crcl, dialysis, hepatic)
]
for dose, reference in results:
    print(f'{dose} ref: {reference}')


# print blank line to separate results and references
print()


print('References:')
for num, ref in enumerate(reference_list, start=1):
    print(f'{num}. {ref}')
