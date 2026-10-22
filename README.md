# Influenza Antiviral Medication Dosage Check

A command-line tool that checks dosing for four influenza antivirals: **oseltamivir, zanamivir, peramivir, and baloxavir**. Each result includes the reference it is based on.

I am a community pharmacist in Taiwan. At the counter, patients sometimes mention liver or kidney problems. Even without them, the dosage can vary with age, weight, and whether it is used for treatment or prevention. Pharmacists must review every prescription before dispensing, so I built this tool to help with that review. It covers the three antivirals most often dispensed in community pharmacies (oseltamivir, zanamivir, and baloxavir), plus peramivir.


## Features

- **All four antivirals:** results from one set of patient data
- **Age:** minimum age for each drug, and age-based dosing
- **Weight:** mg/kg dosing for infants (oseltamivir), mg/kg dosing for infants and children (peramivir), and weight bands for oseltamivir and baloxavir
- **Renal function:** accounts for creatinine clearance (CrCl), hemodialysis, or peritoneal dialysis
- **Hepatic function:** accounts for Child-Pugh class
- **Treatment or prevention:** dosing based on which is selected
- **Input validation:** re-prompts when a value is not a number or is out of range

## How it works

Each dosing function checks restrictions in a fixed order. If a restriction applies, it returns a message right away. Otherwise, it returns the dose. The diagram below shows the order for oseltamivir.

```mermaid
flowchart TD
    A["Patient data"] --> B{"Age under 1 month?"}
    B -- Yes --> B1["Not indicated"]
    B -- No --> C{"Prevention and age under 3 months?"}
    C -- Yes --> C1["Not recommended"]
    C -- No --> D["Base dose (mg) by age and weight"]
    D --> E{"Severe hepatic impairment?"}
    E -- Yes --> E1["Not studied"]
    E -- No --> F{"CrCl 60 mL/min or below, or on dialysis?"}
    F -- Yes --> H{"Age 13 years or older?"}
    H -- No --> H1["Insufficient data in children"]
    H -- Yes --> H2["Dose adjustment by renal function or dialysis status, for treatment or prevention"]
    F -- No --> G{"Treatment or prevention?"}
    G -- Treatment --> G1["Base dose BID for 5 days"]
    G -- Prevention --> G2["Base dose QD for 10 days"]
```

## How to run

Requires Python 3 (tested with Python 3.12). No external packages are needed.

```bash
git clone https://github.com/ChihYiLin8306/influenza-antivirals-dosage-check.git
cd influenza-antivirals-dosage-check
python3 main.py
```

### Example

A 35-year-old patient weighing 68 kg, with CrCl 45 mL/min, no dialysis, normal hepatic function, for treatment:

```text
Age (years): 35
Age (months, 0-11; press Enter if under 1 month or unknown):
Weight (kg): 68
CrCl (mL/min) (press Enter if unknown; no renal dose adjustment will be applied): 45
Dialysis:
1. none
2. hemodialysis
3. peritoneal dialysis
Enter option number: 1
Hepatic function (Child-Pugh):
1. normal
2. mild
3. moderate
4. severe
Enter option number: 1
goal:
1. treatment
2. prevention
Enter option number: 1
oseltamivir 30mg, BID, 5days ref: 5
zanamivir 10mg, BID, 5days, no dose adjustment needed for renal or hepatic impairment. ref: 1,7
peramivir 100mg, single IV infusion over at least 15 minutes. ref: 2
baloxavir 40mg, once. Avoid co-administration with dairy products, calcium-fortified beverages, laxatives, antacids, or oral supplements containing calcium, iron, magnesium, selenium, or zinc. ref: 4

References:
1. Pediatric Infectious Diseases Society of Taiwan: Recommendations for the use of antiviral treatment of anti-influenza agents in children (3rd revision, Aug 25, 2024)
2. RAPIACTA (peramivir) Taiwan package insert (Mar 2025)
3. CDC: Influenza Antiviral Medications: Summary for Clinicians (Mar 10, 2026)
4. XOFLUZA (baloxavir marboxil) Taiwan package insert (Mar 2025)
5. TAMIFLU (oseltamivir) Taiwan package insert (Jun 2019)
6. Drugs.com
7. RELENZA (zanamivir) Taiwan package insert (Oct 13, 2017)
```

## How to run the tests

```bash
python3 test_influenza_medication_dosage.py
```

If all tests pass, you will see:

```text
oseltamivir passed (32 cases)
zanamivir passed (8 cases)
peramivir passed (19 cases)
baloxavir passed (11 cases)
All 70 cases passed
```

The test file contains 70 patient cases. Each case lists the patient data and the expected result. The cases were chosen by boundary value analysis: each age, weight, and CrCl cut-off is tested on both sides. For dialysis status, hepatic function, and treatment or prevention, every option that changes the result is tested. The tests run every line of the dosing code (100% statement coverage, measured with coverage.py).

The code follows PEP 8 and was checked with Flake8.

## Project structure

| File | Purpose |
|---|---|
| `main.py` | Collects patient data and prints the results |
| `influenza_medication_dosage.py` | Dosing rules and reference list (no `input()` or `print()`) |
| `test_influenza_medication_dosage.py` | Test cases for all four dosing functions |

The dosing rules are kept separate from user interaction, so they can be tested without typing any input, and could be reused in another interface, such as a web page.

## Design decisions

This section explains where sources differ, or where community pharmacy practice in Taiwan shaped the design. Because the tool is designed for practice in Taiwan, it follows Taiwanese sources first, and uses the CDC only where Taiwanese sources are silent or unclear. For children, it generally follows the Pediatric Infectious Diseases Society of Taiwan (ref 1), because its recommendations are written specifically for pediatric patients. Exceptions are explained below.

### Practical considerations

- **CrCl is optional.** During medication counseling at a community pharmacy, most patients do not know their own CrCl. In that case, the pharmacist can only assume that no renal dose adjustment is needed, and explain this to the patient verbally. So CrCl can be left blank. The tool then does not adjust the dose based on CrCl. Dialysis status is still taken into account, since patients usually know whether they are on dialysis. Peramivir is the exception: for hemodialysis patients, the tool asks for CrCl, because the dose still depends on renal function.

### Age

- **Oseltamivir treatment: 1 month and older,** per ref 1. The Taiwan package insert gives a dose for infants under 1 year, but states that efficacy in this age group has not been established (ref 5). The CDC recommends treatment at any age (ref 3).
- **Oseltamivir prevention: 3 months and older,** per ref 1 and the CDC (ref 3). The Taiwan package insert gives prevention doses only from 1 year (ref 5).
- **Zanamivir treatment: 5 years and older,** per ref 1 and the Taiwan package insert (ref 7). In the US, treatment is approved from age 7 (ref 3).
- **Peramivir pediatric age range: 1 month to under 18 years,** per ref 1. The dosing section of the Taiwan package insert refers only to "children" without an age range, although its pharmacokinetic data include children under 16 years (ref 2). The CDC gives a pediatric dose for ages 6 months to 12 years (ref 3).

### Prevention duration

- **10 days for oseltamivir and zanamivir.** The dose follows ref 1, and the duration follows the Taiwan package inserts (refs 5 and 7). Ref 1 and the CDC (ref 3) recommend 7 days. Because sources in Taiwan give both 7 and 10 days, the tool uses the longer, more conservative duration.

### Dose

- **Peramivir pediatric dose: 10 mg/kg (maximum 600 mg),** per the Taiwan package insert (ref 2), which falls within the 10 to 12 mg/kg range of ref 1. The CDC recommends 12 mg/kg (ref 3).
- **Baloxavir dose by weight: 20 mg under 20 kg, 40 mg from 20 to under 80 kg, and 80 mg for 80 kg and above.** The 20 mg dose under 20 kg follows ref 1. The Taiwan package insert has no dose for this group (ref 4), and the CDC recommends 2 mg/kg (ref 3). Because ref 1 does not state which band 20 kg and 80 kg belong to, the tool follows the Taiwan package insert (ref 4) and the CDC (ref 3).

### Renal function

- **Peramivir adult dose by CrCl: 300 mg (up to 600 mg), reduced to 100 mg for CrCl 30 to under 50 and 50 mg for CrCl 10 to under 30,** per the Taiwan package insert (ref 2). The CDC uses the same CrCl cut-offs, but with doses of 600, 200, and 100 mg (ref 3).
- **Peramivir in hemodialysis: dose by CrCl, given after dialysis.** The CDC gives the dose after hemodialysis based on CrCl (ref 3), and the Taiwan package insert advises caution in dose adjustment for CrCl below 10 and for hemodialysis (ref 2). The tool combines both: it asks for CrCl, gives the dose after dialysis, and shows a caution message for CrCl below 10.
- **Peramivir in children with renal impairment: no dose given,** because the Taiwan package insert reports no clinical experience (ref 2). The CDC includes pediatric renal dosing based on the US package insert (ref 3).

## Known limitations

- **Only the first restriction is shown.** When a patient meets more than one restriction (for example, severe hepatic impairment and dialysis), the tool shows only the first one it checks.
- **Inputs are not checked for clinical plausibility.** For example, the tool accepts a high CrCl in a patient on dialysis.
- **CrCl must be calculated beforehand.** The tool does not calculate CrCl from serum creatinine.
- **The dose is not converted to a dispensing amount.** For example, the tool does not show the volume of oral suspension (mL). This is because the dose is returned as part of the text, not as a separate number.
- **References may become outdated.** The reference list is current as of the dates shown, and package inserts and guidelines may change.

## Future improvements

- Show all applicable restrictions, not only the first one
- Warn when inputs are unlikely together, such as a high CrCl in a patient on dialysis
- Calculate CrCl from serum creatinine with the Cockcroft-Gault equation and the Schwartz equation for children
- Show the dispensing amount, such as the oral suspension volume (mL), by returning the dose as a separate number
- Store cut-off values (such as CrCl thresholds) as named constants
- Add type hints
- Move to pytest for clearer test reports
- Add a web interface, for example with Streamlit

## References

1. Pediatric Infectious Diseases Society of Taiwan: Recommendations for the use of antiviral treatment of anti-influenza agents in children (3rd revision, Aug 25, 2024)
2. RAPIACTA (peramivir) Taiwan package insert (Mar 2025)
3. CDC: Influenza Antiviral Medications: Summary for Clinicians (Mar 10, 2026)
4. XOFLUZA (baloxavir marboxil) Taiwan package insert (Mar 2025)
5. TAMIFLU (oseltamivir) Taiwan package insert (Jun 2019)
6. Drugs.com
7. RELENZA (zanamivir) Taiwan package insert (Oct 13, 2017)

## Use of AI tools

Claude (Anthropic) was used for code review and debugging. All dosing rules, clinical decisions, and source annotations were written by the author.

## Disclaimer

This project is for portfolio purposes only. It is not a medical device and must not be used for clinical decisions. Always check the current package insert and clinical guidelines, and use professional judgment.
