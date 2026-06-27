"""
MediCore AI — Comprehensive seed data
Patients, Doctors, Appointments, Medical Records, Knowledge Base
"""
import asyncio, sys, os, json
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
import asyncpg
from datetime import date, time
from app.config import config

PATIENTS = [
    ("PAT-001","Ravi Kumar",date(1985,3,15),"Male","B+","9876543210","ravi.kumar@email.com","12 MG Road, Bangalore","Sunita Kumar","9876543211","Penicillin","Type 2 Diabetes, Hypertension","active"),
    ("PAT-002","Priya Sharma",date(1992,7,22),"Female","O+","9876543212","priya.s@email.com","45 Indiranagar, Bangalore","Rahul Sharma","9876543213","None","Asthma","active"),
    ("PAT-003","Amit Singh",date(1978,11,8),"Male","A-","9876543214","amit.singh@email.com","78 Koramangala, Bangalore","Neha Singh","9876543215","Sulfa drugs","Coronary Artery Disease","active"),
    ("PAT-004","Sunita Patel",date(1965,5,30),"Female","AB+","9876543216","sunita.p@email.com","23 Jayanagar, Bangalore","Vijay Patel","9876543217","Aspirin","Osteoarthritis, Hypothyroidism","active"),
    ("PAT-005","Deepak Nair",date(2001,9,12),"Male","O-","9876543218","deepak.n@email.com","56 Whitefield, Bangalore","Meera Nair","9876543219","None","None","active"),
    ("PAT-006","Meena Iyer",date(1958,1,25),"Female","B-","9876543220","meena.i@email.com","34 Malleshwaram, Bangalore","Suresh Iyer","9876543221","Codeine","Type 2 Diabetes, CKD Stage 3","active"),
    ("PAT-007","Arjun Das",date(1995,6,18),"Male","A+","9876543222","arjun.das@email.com","89 HSR Layout, Bangalore","Kavya Das","9876543223","None","Anxiety Disorder","active"),
    ("PAT-008","Kavya Menon",date(1988,12,3),"Female","AB-","9876543224","kavya.m@email.com","12 Rajajinagar, Bangalore","Anand Menon","9876543225","Latex","PCOS, Iron deficiency anaemia","active"),
    ("PAT-009","Suresh Reddy",date(1972,4,7),"Male","B+","9876543226","suresh.r@email.com","67 Banashankari, Bangalore","Lakshmi Reddy","9876543227","NSAIDs","COPD, Hypertension","active"),
    ("PAT-010","Anjali Verma",date(2010,8,20),"Female","O+","9876543228","parent.verma@email.com","45 Electronic City, Bangalore","Rohit Verma","9876543229","None","Childhood Asthma","active"),
]

DOCTORS = [
    ("DOC-001","Rajesh Gupta","Cardiologist","Cardiology","MD, DM Cardiology, FACC",18,"9876500001","dr.gupta@medicore.com","Mon-Sat",1500,"active"),
    ("DOC-002","Preethi Nair","General Physician","General Medicine","MBBS, MD General Medicine",12,"9876500002","dr.nair@medicore.com","Mon-Fri",600,"active"),
    ("DOC-003","Suresh Iyer","Neurologist","Neurology","MBBS, MD, DM Neurology",15,"9876500003","dr.iyer@medicore.com","Tue-Sat",1200,"active"),
    ("DOC-004","Ananya Krishnan","Gynaecologist","Obstetrics & Gynaecology","MBBS, MS OBG, FRCOG",10,"9876500004","dr.krishnan@medicore.com","Mon-Sat",1000,"active"),
    ("DOC-005","Vikram Mehta","Orthopaedic Surgeon","Orthopaedics","MBBS, MS Orthopaedics, DNB",14,"9876500005","dr.mehta@medicore.com","Mon-Fri",1100,"active"),
    ("DOC-006","Deepa Sharma","Endocrinologist","Endocrinology","MBBS, MD, DM Endocrinology",9,"9876500006","dr.sharma@medicore.com","Mon-Thu",1300,"active"),
    ("DOC-007","Kiran Rao","Pulmonologist","Pulmonology","MBBS, MD Respiratory Medicine",11,"9876500007","dr.rao@medicore.com","Mon-Sat",900,"active"),
    ("DOC-008","Nalini Bhat","Paediatrician","Paediatrics","MBBS, MD Paediatrics, DCH",16,"9876500008","dr.bhat@medicore.com","Mon-Sat",700,"active"),
    ("DOC-009","Ramesh Pillai","Nephrologist","Nephrology","MBBS, MD, DM Nephrology",13,"9876500009","dr.pillai@medicore.com","Tue-Sat",1400,"active"),
    ("DOC-010","Sonal Joshi","Psychiatrist","Psychiatry","MBBS, MD Psychiatry",8,"9876500010","dr.joshi@medicore.com","Mon-Fri",1000,"active"),
    ("DOC-011","Arun Kumar","Gastroenterologist","Gastroenterology","MBBS, MD, DM Gastro",12,"9876500011","dr.kumar@medicore.com","Mon-Sat",1200,"active"),
    ("DOC-012","Leela Menon","Ophthalmologist","Ophthalmology","MBBS, MS Ophthalmology",10,"9876500012","dr.leela@medicore.com","Mon-Fri",800,"active"),
]

APPOINTMENTS = [
    ("APT-001","PAT-001","DOC-001",date(2024,8,15),time(10,0),"Cardiology","Chest pain and shortness of breath","completed","Stress ECG ordered"),
    ("APT-002","PAT-001","DOC-006",date(2024,8,22),time(11,30),"Endocrinology","Diabetes follow-up and HbA1c review","completed","HbA1c 7.8 — medication adjusted"),
    ("APT-003","PAT-002","DOC-007",date(2024,9,1),time(9,0),"Pulmonology","Asthma exacerbation — wheezing","completed","Inhaler technique corrected, dose increased"),
    ("APT-004","PAT-003","DOC-001",date(2024,9,5),time(14,0),"Cardiology","Post angioplasty follow-up","completed","Recovery good, medications continued"),
    ("APT-005","PAT-004","DOC-005",date(2024,9,10),time(10,30),"Orthopaedics","Knee pain — difficulty walking","completed","X-ray shows moderate OA, physio recommended"),
    ("APT-006","PAT-005","DOC-002",date(2024,9,15),time(8,30),"General Medicine","Fever and sore throat for 3 days","completed","Viral pharyngitis, symptomatic treatment"),
    ("APT-007","PAT-006","DOC-009",date(2024,9,18),time(11,0),"Nephrology","CKD monitoring — creatinine check","completed","eGFR stable, diet restrictions reinforced"),
    ("APT-008","PAT-007","DOC-010",date(2024,9,20),time(15,0),"Psychiatry","Anxiety and panic attacks","completed","CBT started, low dose SSRI prescribed"),
    ("APT-009","PAT-008","DOC-004",date(2024,10,1),time(9,30),"Gynaecology","PCOS follow-up, irregular cycles","completed","Metformin continued, lifestyle counselling"),
    ("APT-010","PAT-009","DOC-007",date(2024,10,5),time(10,0),"Pulmonology","COPD exacerbation — increased breathlessness","completed","Bronchodilator adjusted, O2 sat monitored"),
    ("APT-011","PAT-010","DOC-008",date(2024,10,8),time(8,0),"Paediatrics","Child asthma follow-up, school spirometry","completed","Peak flow improved, controller medication continued"),
    ("APT-012","PAT-001","DOC-001",date(2024,11,15),time(10,0),"Cardiology","Cardiology quarterly review","scheduled","Bring previous ECG and echo reports"),
    ("APT-013","PAT-002","DOC-004",date(2024,11,20),time(11,0),"Gynaecology","Annual gynaecology check-up","scheduled","Pap smear due"),
    ("APT-014","PAT-006","DOC-009",date(2024,11,25),time(9,0),"Nephrology","CKD 3-month review","scheduled","Bring urine protein report"),
]

RECORDS = [
    ("REC-001","PAT-001","DOC-001",date(2024,8,15),
     "Stable angina with exertional chest pain",
     "Chest tightness on exertion, shortness of breath, fatigue",
     "Tab Aspirin 75mg OD, Tab Metoprolol 25mg BD, Tab Atorvastatin 40mg HS, Tab Nitroglycerin SOS",
     "ECG: ST depression in V4-V6. Echo: EF 55%, mild LVH. Stress test: positive at 7 METS",
     {"bp":"138/88","hr":"82","temp":"36.8","spo2":"97","weight":"78","height":"172"},
     date(2024,11,15),"Stress echo scheduled. Lifestyle modification advised."),

    ("REC-002","PAT-001","DOC-006",date(2024,8,22),
     "Type 2 Diabetes Mellitus — suboptimal control",
     "Increased thirst, frequent urination, fatigue",
     "Tab Metformin 1000mg BD, Tab Sitagliptin 100mg OD, Tab Glimepiride 2mg OD before breakfast",
     "HbA1c: 7.8% (target <7%). FBS: 142 mg/dL. PPBS: 198 mg/dL. Creatinine: 1.1 mg/dL",
     {"bp":"136/84","hr":"78","temp":"36.6","spo2":"98","weight":"78","height":"172"},
     date(2024,11,22),"Glimepiride dose increased. Dietitian referral given."),

    ("REC-003","PAT-002","DOC-007",date(2024,9,1),
     "Moderate persistent asthma — acute exacerbation",
     "Wheezing, cough, chest tightness, nocturnal symptoms",
     "Inhaler Budesonide/Formoterol 200/6mcg BD, Salbutamol inhaler SOS, Montelukast 10mg HS",
     "Peak flow: 68% predicted. Spirometry: FEV1/FVC 0.68. Chest X-ray: hyperinflation",
     {"bp":"110/70","hr":"96","temp":"37.0","spo2":"95","weight":"58","height":"163"},
     date(2024,10,1),"Peak flow diary to be maintained. Allergen avoidance counselling done."),

    ("REC-004","PAT-003","DOC-001",date(2024,9,5),
     "Post PTCA (Percutaneous Transluminal Coronary Angioplasty) follow-up",
     "Minimal chest discomfort, mild fatigue — improving",
     "Tab Aspirin 75mg OD, Tab Clopidogrel 75mg OD, Tab Atorvastatin 80mg HS, Tab Ramipril 5mg OD, Tab Metoprolol 25mg BD",
     "ECG: Normal sinus rhythm. Echo: EF 50%, anterior wall hypokinesia improving. Lipids: LDL 68 mg/dL",
     {"bp":"124/78","hr":"68","temp":"36.5","spo2":"98","weight":"82","height":"175"},
     date(2025,3,5),"Cardiac rehab programme enrolled. Dual antiplatelet for 12 months."),

    ("REC-005","PAT-004","DOC-005",date(2024,9,10),
     "Osteoarthritis both knees — moderate grade",
     "Bilateral knee pain, morning stiffness <30 minutes, crepitus",
     "Tab Paracetamol 500mg TDS, Diclofenac gel topical BD, Cap Glucosamine 1500mg OD",
     "X-ray knees: Grade 2-3 OA changes bilaterally. Joint space narrowing medial compartment.",
     {"bp":"142/88","hr":"74","temp":"36.7","spo2":"98","weight":"72","height":"158"},
     date(2025,3,10),"Physiotherapy 3x/week. Weight reduction target 5 kg."),

    ("REC-006","PAT-006","DOC-009",date(2024,9,18),
     "Chronic Kidney Disease Stage 3 with Diabetic Nephropathy",
     "Mild ankle swelling, fatigue, decreased urine output",
     "Tab Losartan 50mg OD, Tab Furosemide 40mg OD, Tab Calcium carbonate 500mg TDS, Erythropoietin 4000IU SC weekly",
     "Creatinine: 2.1 mg/dL. eGFR: 34 mL/min. Urine protein: 2+. Hb: 9.8 g/dL. USG: bilateral small kidneys",
     {"bp":"148/92","hr":"80","temp":"36.5","spo2":"97","weight":"62","height":"155"},
     date(2024,12,18),"Renal diet chart given. Nephrology review in 3 months."),

    ("REC-007","PAT-007","DOC-010",date(2024,9,20),
     "Generalised Anxiety Disorder with Panic Disorder",
     "Palpitations, sweating, dizziness, excessive worry, insomnia",
     "Tab Escitalopram 10mg OD (morning), Tab Clonazepam 0.25mg SOS (max 1/day), Cap Melatonin 3mg HS",
     "PHQ-9: 12 (moderate depression). GAD-7: 16 (severe anxiety). Thyroid: Normal. ECG: Normal.",
     {"bp":"118/74","hr":"88","temp":"36.6","spo2":"99","weight":"68","height":"176"},
     date(2024,11,20),"CBT sessions weekly. Sleep hygiene counselling. Avoid caffeine."),

    ("REC-008","PAT-008","DOC-004",date(2024,10,1),
     "Polycystic Ovary Syndrome (PCOS) with Insulin Resistance",
     "Irregular periods (cycles 45-60 days), acne, weight gain, hirsutism",
     "Tab Metformin 500mg BD (with food), Cap Inositol 2g OD, OCP Ethinyl Estradiol/Drospirenone (Yasmin) for cycle regulation",
     "USG: Multiple follicles both ovaries. LH/FSH ratio: 2.8. Testosterone: 68 ng/dL (elevated). HbA1c: 5.8% (pre-diabetic). AMH: 8.2 ng/mL",
     {"bp":"112/72","hr":"76","temp":"36.8","spo2":"99","weight":"74","height":"162"},
     date(2025,1,1),"Low GI diet advised. Exercise 150 min/week. Dermatology referral for acne."),
]

KNOWLEDGE_DOCS = [

    ("symptoms", "Common Symptoms and What They May Indicate", """
FEVER:
- Temperature above 37.5°C (99.5°F) is considered fever
- Low grade (37.5-38.5°C): viral infections, mild bacterial infections
- High grade (>39°C): serious bacterial infection, malaria, dengue, typhoid
- Fever with rash: dengue, measles, chickenpox, drug reaction
- Fever with rigors/chills: malaria, severe bacterial infection, UTI
- Fever with headache and stiff neck: MENINGITIS — EMERGENCY, call 112
- Management: Paracetamol 500-1000mg every 6 hours, fluids, rest

CHEST PAIN:
- Cardiac chest pain: crushing, pressure, radiates to left arm/jaw, sweating
  → HEART ATTACK EMERGENCY — Call 112 immediately
- Pleuritic chest pain: sharp, worsens with breathing → pleuritis, PE
- Burning epigastric pain: GERD, peptic ulcer
- Musculoskeletal: localized, worsens with touch/movement
- Anxiety-related: accompanied by palpitations, breathlessness, tingling

HEADACHE:
- Tension headache: bilateral, band-like pressure, most common type
- Migraine: unilateral, throbbing, with nausea/vomiting, photophobia
- Cluster headache: severe, around one eye, occurs in clusters
- "Thunderclap" headache: sudden worst headache of life → SUBARACHNOID HEMORRHAGE EMERGENCY
- Headache with fever + neck stiffness → MENINGITIS EMERGENCY

SHORTNESS OF BREATH:
- Sudden onset: pulmonary embolism, pneumothorax, acute heart failure — EMERGENCY
- With wheezing: asthma, COPD exacerbation
- On exertion: heart failure, COPD, anaemia
- With chest pain: ACS, PE — EMERGENCY
- Orthopnoea (lying flat): heart failure

ABDOMINAL PAIN:
- Right upper quadrant: gallstones, hepatitis, cholecystitis
- Right lower quadrant: appendicitis (fever + nausea), ovarian cyst
- Left lower quadrant: diverticulitis, IBS, hernia
- Central/periumbilical: appendicitis (early), small bowel obstruction
- Epigastric: peptic ulcer, GERD, pancreatitis
- Sudden severe: perforation, rupture — EMERGENCY

DIZZINESS AND VERTIGO:
- BPPV: brief episodes triggered by head position change
- Labyrinthitis/vestibular neuritis: continuous vertigo with nausea
- Meniere's disease: vertigo + tinnitus + hearing loss
- Central vertigo (stroke): sudden onset, severe, with other neurological symptoms — EMERGENCY
    """, "symptoms", "fever,chest pain,headache,breathlessness,abdominal pain,dizziness"),

    ("diseases", "Diabetes Mellitus — Complete Guide", """
WHAT IS DIABETES:
- Chronic condition where body cannot properly regulate blood glucose
- Type 1: autoimmune destruction of insulin-producing beta cells; insulin dependent
- Type 2: insulin resistance + progressive beta cell failure; most common (90%)
- Gestational: during pregnancy; increased risk of Type 2 later

DIAGNOSTIC CRITERIA:
- Fasting blood glucose (FBS) ≥ 126 mg/dL on two occasions
- Random blood glucose ≥ 200 mg/dL with symptoms
- HbA1c ≥ 6.5% (reflects 3-month average blood glucose)
- OGTT 2-hour glucose ≥ 200 mg/dL

PRE-DIABETES:
- FBS 100-125 mg/dL (Impaired Fasting Glucose)
- HbA1c 5.7-6.4%
- Reversible with lifestyle changes — weight loss + exercise

SYMPTOMS:
- Classical: Polydipsia (excess thirst), Polyuria (frequent urination),
  Polyphagia (excess hunger), unexplained weight loss
- Others: Fatigue, blurred vision, slow wound healing, recurrent infections,
  tingling in hands/feet (neuropathy)

TREATMENT:
- Lifestyle: diet (low glycaemic index, portion control), exercise 150 min/week
- Oral medications:
  Metformin (first line): reduces hepatic glucose production
  Sulfonylureas (Glimepiride, Glibenclamide): stimulate insulin secretion
  DPP-4 inhibitors (Sitagliptin, Vildagliptin): incretin effect
  SGLT2 inhibitors (Dapagliflozin, Empagliflozin): renal glucose excretion
  GLP-1 agonists (Liraglutide): weight loss + glucose control
- Insulin: Type 1 (mandatory), Type 2 (when oral agents fail)

MONITORING:
- Self monitoring blood glucose: FBS target <130, PPBS <180 mg/dL
- HbA1c: target <7% (check every 3 months until stable, then 6 monthly)
- Annual: kidney function, urine protein, lipids, eye check, foot exam

COMPLICATIONS:
- Microvascular: diabetic retinopathy (blindness), nephropathy (kidney failure), neuropathy
- Macrovascular: heart attack, stroke, peripheral arterial disease
- Diabetic foot: neuropathy + poor circulation → ulcers → amputation risk

HYPOGLYCAEMIA (LOW BLOOD SUGAR < 70 mg/dL):
- Symptoms: sweating, trembling, palpitations, confusion, loss of consciousness
- Treatment: 15g fast-acting carbs (glucose tablet, sugar water, fruit juice)
- If unconscious: glucagon injection or call 112
    """, "diseases", "diabetes,blood sugar,insulin,HbA1c,hyperglycemia,hypoglycemia"),

    ("diseases", "Hypertension — Diagnosis, Treatment and Monitoring", """
BLOOD PRESSURE CLASSIFICATION (2023 Guidelines):
Normal:           < 120/80 mmHg
Elevated:         120-129 / <80 mmHg
Stage 1 HTN:      130-139 / 80-89 mmHg
Stage 2 HTN:      ≥ 140 / ≥ 90 mmHg
Hypertensive Crisis: ≥ 180/120 mmHg — EMERGENCY

HYPERTENSIVE EMERGENCY (≥180/120 with organ damage):
- Symptoms: severe headache, visual changes, chest pain, confusion
- Action: Call 112 immediately, do NOT take extra BP tablets without doctor

CAUSES:
- Primary (essential): 90-95% — genetic + lifestyle factors
- Secondary: kidney disease, thyroid disorders, sleep apnoea, drug-induced (NSAIDs, OCP)

SYMPTOMS:
- Often asymptomatic ("silent killer") — regular monitoring essential
- When severe: headache, dizziness, nosebleed, blurred vision, chest pain

DIAGNOSIS:
- Two readings on two separate occasions
- 24-hour ambulatory BP monitoring for white coat hypertension
- Home BP monitoring: average of 14 days (morning + evening)

TREATMENT — LIFESTYLE (all stages):
- DASH diet: low sodium (<2.3g/day), rich in potassium, calcium, magnesium
- Reduce alcohol: <2 units/day men, <1 unit/day women
- Exercise: 150 min/week moderate aerobic
- Weight loss: every 1 kg reduction lowers BP by ~1 mmHg
- Stop smoking
- Stress management

TREATMENT — MEDICATIONS:
First line:
  ACE inhibitors: Ramipril, Enalapril (avoid in pregnancy, bilateral RAS)
  ARBs: Losartan, Telmisartan (fewer cough side effects than ACEi)
  Calcium channel blockers: Amlodipine, Nifedipine (good for elderly)
  Thiazide diuretics: Hydrochlorothiazide, Indapamide

Combination therapy:
  ACEi/ARB + CCB or Diuretic (for Stage 2)
  Triple therapy: ACEi + CCB + Diuretic

TARGET BP:
  General: <130/80 mmHg
  Elderly (>65): <140/90 mmHg
  Diabetics: <130/80 mmHg
  CKD: <130/80 mmHg

MONITORING:
- Home BP twice daily (morning before medication, evening)
- Doctor review: 4-6 weekly until target, then 3-6 monthly
- Annual: kidney function, electrolytes, urine protein, ECG, eye exam
    """, "diseases", "hypertension,blood pressure,antihypertensive,BP monitoring"),

    ("diseases", "Respiratory Diseases — Asthma and COPD", """
ASTHMA:

DEFINITION: Chronic inflammatory airway disease — reversible airway obstruction

TRIGGERS: Allergens (dust, pollen, mould), cold air, exercise, smoke,
          strong smells, respiratory infections, stress, NSAIDs

SYMPTOMS:
- Episodic wheeze, breathlessness, chest tightness, cough (often nocturnal)
- Reversible with bronchodilators
- Severity: intermittent, mild persistent, moderate persistent, severe persistent

DIAGNOSIS:
- Spirometry: FEV1/FVC <0.7 with ≥12% reversibility after bronchodilator
- Peak flow variability >20%

TREATMENT (Step-up approach):
Step 1: SABA inhaler (Salbutamol) as needed
Step 2: Low-dose ICS (Budesonide 200mcg BD) + SABA
Step 3: Low-dose ICS + LABA (Formoterol) combination
Step 4: Medium-dose ICS/LABA + LAMA (Tiotropium)
Step 5: High-dose ICS/LABA + specialist referral (biologic therapy)

ACUTE ASTHMA ATTACK:
1. Sit upright, stay calm
2. Use salbutamol inhaler: 4-8 puffs via spacer every 20 minutes
3. If no improvement in 15 minutes: CALL 112

COPD (Chronic Obstructive Pulmonary Disease):

DEFINITION: Irreversible airway obstruction — emphysema + chronic bronchitis

RISK FACTORS: Smoking (main), biomass fuel exposure, occupational dust,
              recurrent childhood infections, Alpha-1 antitrypsin deficiency

SYMPTOMS:
- Chronic productive cough (especially morning)
- Progressive breathlessness on exertion
- Wheeze, barrel chest in advanced disease

DIAGNOSIS:
- Spirometry POST bronchodilator: FEV1/FVC <0.7
- GOLD staging by FEV1% predicted

TREATMENT:
- STOP SMOKING: single most important intervention; slows progression
- SABA: Salbutamol for immediate relief
- LAMA: Tiotropium 18mcg OD (cornerstone of COPD management)
- LABA: Salmeterol, Formoterol
- ICS + LABA combination: for frequent exacerbations
- Pulmonary rehabilitation: improves exercise tolerance and quality of life
- Oxygen: for SpO2 <88% at rest (long-term oxygen therapy)
- Vaccinations: influenza (annual), pneumococcal (every 5 years)
    """, "diseases", "asthma,COPD,inhaler,breathlessness,wheeze,spirometry"),

    ("diseases", "Heart Disease — CAD, Heart Failure and Prevention", """
CORONARY ARTERY DISEASE (CAD):

RISK FACTORS:
- Modifiable: smoking, hypertension, diabetes, dyslipidaemia, obesity,
              physical inactivity, stress, diet
- Non-modifiable: age (men >45, women >55), male sex, family history

PRESENTATION:
- Stable angina: chest tightness on exertion, relieved by rest or nitrates
- Acute Coronary Syndrome (ACS): includes NSTEMI and STEMI
- STEMI: complete blockage → EMERGENCY (call 112, time = myocardium)

HEART ATTACK SYMPTOMS (STEMI/NSTEMI):
- Severe crushing chest pain (often radiating to left arm, jaw, back)
- Profuse sweating, nausea, vomiting
- Shortness of breath
- Sense of impending doom
- Women: may present with atypical symptoms (fatigue, back pain, nausea)

WHAT TO DO IN SUSPECTED HEART ATTACK:
1. Call 112 immediately
2. Chew 300mg aspirin if not allergic and not already taking
3. Loosen clothing, sit or lie in comfortable position
4. Stay calm, do NOT drive yourself to hospital
5. Note time of symptom onset — crucial for treatment decisions

TREATMENT:
- Acute: PPCI (balloon angioplasty) ideally within 90 minutes of presentation
- Medications: Aspirin + Clopidogrel (dual antiplatelet), Statins, Beta blockers, ACE inhibitors
- Cardiac rehabilitation

HEART FAILURE:
- Heart cannot pump enough blood to meet body's needs
- HFrEF (EF <40%): Guideline Directed Medical Therapy
  ACE inhibitors/ARBs, Beta blockers, MRA (spironolactone), SGLT2 inhibitors, Diuretics
- Symptoms: breathlessness, leg swelling, fatigue, orthopnoea

LIPID TARGETS FOR CAD PATIENTS:
- LDL < 70 mg/dL (very high risk)
- LDL < 55 mg/dL (extremely high risk: post-ACS, diabetes with organ damage)
- Use high-intensity statin: Atorvastatin 40-80mg or Rosuvastatin 20-40mg

PREVENTION:
- Healthy diet: Mediterranean or DASH diet
- Exercise: 150 min/week moderate or 75 min/week vigorous
- No smoking
- Control BP (<130/80), diabetes (HbA1c <7%), cholesterol (LDL <100)
    """, "diseases", "heart attack,angina,CAD,heart failure,coronary,cardiac,cholesterol"),

    ("medications", "Common Medications — Uses, Dosages and Side Effects", """
PAIN MEDICATIONS:

Paracetamol (Acetaminophen):
- Uses: Fever, mild to moderate pain (headache, toothache, muscle pain)
- Dose: 500-1000mg every 4-6 hours. Max: 4000mg/day (3000mg if liver disease)
- Side effects: Rare at therapeutic doses. Overdose causes fatal liver failure
- Caution: Alcohol use, liver disease — reduce dose or avoid

Ibuprofen (NSAID):
- Uses: Pain, inflammation, fever
- Dose: 400mg TDS with food. Max: 1200mg/day OTC, up to 2400mg with prescription
- Side effects: GI upset, ulcers, increased BP, kidney injury, cardiovascular risk
- Avoid: Peptic ulcer, kidney disease, heart failure, aspirin allergy, pregnancy (3rd trimester)

Diclofenac:
- Uses: Musculoskeletal pain, arthritis, post-surgical pain
- Dose: 50mg BD or TDS oral. 75mg SR once or twice daily
- Side effects: GI (take with food), hepatotoxicity, cardiovascular risk

ANTIBIOTICS:

Amoxicillin:
- Uses: Ear infections, throat, chest, UTI, dental infections
- Dose: 250-500mg TDS for 5-7 days
- Side effects: Diarrhoea, rash, nausea
- Allergy: Penicillin allergy — do not use

Azithromycin (Z-pack):
- Uses: Respiratory infections, STIs, atypical pneumonia
- Dose: 500mg day 1, then 250mg for 4 days (or 500mg OD for 3 days)
- Side effects: GI upset, QT prolongation (avoid with other QT-prolonging drugs)

Ciprofloxacin:
- Uses: UTI, GI infections, some respiratory infections
- Dose: 500mg BD for 3-7 days (UTI), up to 14 days (complicated)
- Side effects: Tendon rupture (avoid in athletes), photosensitivity, QT prolongation
- Caution: Avoid in children, pregnancy

CARDIOVASCULAR MEDICATIONS:

Aspirin 75mg (low dose):
- Uses: Antiplatelet for CAD, post-heart attack, stroke prevention
- Take: Once daily after food
- Side effects: GI bleeding, peptic ulcer
- Note: Take indefinitely unless doctor advises to stop

Atorvastatin:
- Uses: Lower LDL cholesterol, prevent heart attack and stroke
- Dose: 10-80mg once daily at night
- Side effects: Muscle pain (myalgia), elevated liver enzymes (rare)
- Note: Grapefruit juice interaction — avoid

Metformin:
- Uses: Type 2 diabetes (first-line), PCOS, pre-diabetes
- Dose: Start 500mg BD with food, increase to 1000mg BD over weeks
- Side effects: GI (nausea, diarrhoea) — usually improves with time
- Hold before CT contrast and surgery
    """, "medications", "paracetamol,ibuprofen,aspirin,metformin,antibiotics,statins,side effects"),

    ("medications", "Drug Interactions — Critical Combinations to Avoid", """
CRITICAL DRUG INTERACTIONS:

1. ASPIRIN + WARFARIN:
   Risk: Major bleeding risk (GI bleed, intracranial bleed)
   Management: Avoid unless absolutely necessary (e.g., mechanical heart valve)
   Monitor: INR closely if combined under specialist supervision

2. METFORMIN + CONTRAST DYE (CT/MRI):
   Risk: Lactic acidosis due to contrast-induced AKI
   Action: STOP Metformin 48 hours before contrast procedure
   Restart: Only after kidney function confirmed normal 48 hours post-procedure

3. WARFARIN + ANTIBIOTICS (Metronidazole, Ciprofloxacin, Azithromycin):
   Risk: Warfarin levels increase significantly → bleeding risk
   Action: Monitor INR closely, reduce warfarin dose if needed

4. ACE INHIBITORS + POTASSIUM SUPPLEMENTS/SPIRONOLACTONE:
   Risk: Hyperkalaemia (dangerous high potassium → cardiac arrest)
   Monitor: Potassium levels within 1-2 weeks of starting combination

5. SSRIs + MAOIs:
   Risk: Serotonin syndrome — LIFE THREATENING
   (Fever, confusion, muscle rigidity, seizures)
   Action: 14-day washout between switching SSRIs and MAOIs

6. STATINS + MACROLIDE ANTIBIOTICS (Clarithromycin, Erythromycin):
   Risk: Statin levels increase → Rhabdomyolysis (muscle breakdown → kidney failure)
   Action: Temporarily stop statin during antibiotic course or use Azithromycin instead

7. CIPROFLOXACIN + THEOPHYLLINE:
   Risk: Theophylline toxicity (seizures, arrhythmias)
   Action: Reduce theophylline dose by 30-50%, monitor levels

8. NSAIDs + ACE INHIBITORS/ARBs:
   Risk: Reduced antihypertensive effect + AKI (especially in elderly, dehydration)
   Action: Monitor kidney function; use Paracetamol instead if possible

9. DIGOXIN + AMIODARONE:
   Risk: Digoxin toxicity (bradycardia, arrhythmias, nausea, visual changes)
   Action: Reduce digoxin dose by 50% when starting amiodarone

10. ORAL CONTRACEPTIVES + ENZYME INDUCERS (Rifampicin, some anti-epileptics):
    Risk: OCP failure → unintended pregnancy
    Action: Use additional contraception; switch to depot/IUD
    """, "medications", "drug interaction,warfarin,metformin,aspirin,contraindication"),

    ("procedures", "Common Medical Procedures — What to Expect", """
BLOOD TESTS:

Complete Blood Count (CBC/FBC):
- Measures: RBC, WBC, haemoglobin, platelets
- Normal Hb: Men 13.5-17.5 g/dL, Women 12-16 g/dL
- Fasting: Not required
- Result time: Same day to 24 hours

Fasting Blood Glucose (FBS):
- Fast: 8-12 hours (water allowed)
- Normal: 70-100 mg/dL; Pre-diabetes: 100-125; Diabetes: ≥126 mg/dL
- Tip: Take morning before breakfast and medications

HbA1c:
- Fasting: Not required (reflects 3-month average)
- Normal: <5.7%; Pre-diabetes: 5.7-6.4%; Diabetes: ≥6.5%

Lipid Profile:
- Fasting: 9-12 hours (water allowed)
- Targets (general): Total cholesterol <200, LDL <100, HDL >40 (men), >50 (women), TG <150

Kidney Function Tests (KFT/RFT):
- Creatinine, BUN, uric acid, electrolytes
- Normal creatinine: Men 0.7-1.2 mg/dL, Women 0.5-1.0 mg/dL
- eGFR: >60 = normal kidney function

IMAGING:

ECG (Electrocardiogram):
- Records heart's electrical activity
- Non-invasive, takes 5 minutes
- Used for: arrhythmias, heart attack, LVH, electrolyte abnormalities

Echocardiogram (Echo):
- Ultrasound of heart
- Shows: heart chambers, valves, ejection fraction, wall motion
- Normal EF: 55-70%

Spirometry:
- Measures lung function: FVC, FEV1, FEV1/FVC ratio
- Requires: 4 hours without SABA, 12 hours without LABA
- Used for: asthma diagnosis, COPD staging, pre-op assessment

CT Scan:
- Contrast CT: drink water 4 hours before; inform about kidney disease, metformin
- Non-contrast CT: no special preparation
- Radiation: equivalent to 100-200 chest X-rays depending on body part
    """, "procedures", "ECG,CBC,HbA1c,spirometry,CT scan,blood test,echocardiogram"),

    ("lab_values", "Laboratory Reference Ranges — Normal Values Guide", """
HAEMATOLOGY:
Haemoglobin:     Men: 13.5-17.5 g/dL | Women: 12.0-16.0 g/dL
RBC count:       Men: 4.5-5.5 million/μL | Women: 4.0-5.0 million/μL
WBC:             4,000-11,000/μL
Neutrophils:     40-70% (elevated in bacterial infection)
Lymphocytes:     20-40% (elevated in viral infection)
Platelets:       150,000-400,000/μL
ESR:             Men: <15 mm/hr | Women: <20 mm/hr (elevated = inflammation)
CRP:             <5 mg/L (elevated = inflammation, infection)

BIOCHEMISTRY:
Sodium (Na):     135-145 mEq/L
Potassium (K):   3.5-5.0 mEq/L (>6.0 = DANGEROUS — cardiac risk)
Creatinine:      Men: 0.7-1.2 mg/dL | Women: 0.5-1.0 mg/dL
Urea/BUN:        10-50 mg/dL
Uric acid:       Men: 3.4-7.0 mg/dL | Women: 2.4-6.0 mg/dL (>7 = gout risk)
eGFR:            >90 = Normal | 60-89 = Mildly reduced | 30-59 = Stage 3 CKD
Bilirubin total: 0.2-1.2 mg/dL (>1.5 = jaundice)
ALT (SGPT):      7-56 U/L (elevated = liver stress)
AST (SGOT):      10-40 U/L
Alkaline phosphatase: 44-147 U/L

GLUCOSE AND DIABETES:
Fasting glucose: 70-100 mg/dL
Post-prandial:   <140 mg/dL (2 hours after meal)
HbA1c:           <5.7% (Normal) | 5.7-6.4% (Pre-diabetes) | ≥6.5% (Diabetes)
Insulin fasting: 2-25 μU/mL (elevated = insulin resistance)

LIPIDS:
Total cholesterol: <200 mg/dL (desirable)
LDL:              <100 mg/dL (optimal) | <70 for high CV risk | <55 for very high CV risk
HDL:              >40 (men) | >50 (women) (higher = cardioprotective)
Triglycerides:    <150 mg/dL | >500 = pancreatitis risk

THYROID:
TSH:              0.4-4.0 mIU/L (elevated = hypothyroid, low = hyperthyroid)
Free T4:          0.8-1.8 ng/dL
Free T3:          2.3-4.2 pg/mL

IRON STUDIES:
Serum iron:       Men: 60-170 μg/dL | Women: 50-170 μg/dL
Ferritin:         Men: 24-336 ng/mL | Women: 11-307 ng/mL (<15 = iron deficiency)
TIBC:             240-450 μg/dL (elevated in iron deficiency)
    """, "lab_values", "normal range,CBC,HbA1c,creatinine,cholesterol,liver function,thyroid"),

    ("emergency", "Medical Emergency First Aid and Response Guide", """
HEART ATTACK (STEMI):
Recognition: Crushing chest pain, left arm/jaw radiation, sweating, breathlessness
Action:
1. Call 112 immediately — do not drive
2. Chew 300mg Aspirin (if not allergic, not on blood thinners)
3. Loosen tight clothing
4. Sit in comfortable position (semi-reclined if breathless)
5. Stay calm, note time of onset
6. If unconscious and not breathing: start CPR

CPR (Cardiopulmonary Resuscitation):
1. Check responsiveness (tap shoulders, shout)
2. Call 112
3. 30 chest compressions (hard and fast, centre of chest, 5-6 cm depth, 100-120/min)
4. 2 rescue breaths (tilt head, pinch nose, full breath over 1 second)
5. Continue 30:2 until help arrives or AED available

STROKE (FAST):
F — Face drooping (one side)
A — Arm weakness (one arm drifts down)
S — Speech difficulty (slurred or strange)
T — Time to call 112 IMMEDIATELY
Note exact time symptoms started — crucial for treatment (thrombolysis window: 4.5 hours)

ANAPHYLAXIS (SEVERE ALLERGIC REACTION):
Recognition: Hives + throat swelling + breathing difficulty + BP drop after allergen exposure
Action:
1. Call 112
2. Use Epinephrine auto-injector (Epipen) if available: outer thigh, even through clothes
3. Lay patient flat, elevate legs (unless breathing difficulty — then sit up)
4. Second Epipen after 5-15 minutes if no improvement
5. IV antihistamines and steroids in hospital

HYPOGLYCAEMIA (LOW BLOOD SUGAR):
Recognition: Sweating, trembling, confusion, pallor in diabetic patient
Action:
1. Conscious: 15g fast carbs (3-4 glucose tablets OR 150 mL fruit juice OR 4 sugar cubes)
2. Recheck glucose in 15 minutes; repeat if still <70 mg/dL
3. Unconscious: DO NOT give oral fluids; Glucagon injection if available; Call 112

CHOKING:
Mild: Encourage coughing, do not interfere
Severe (cannot cough/speak/breathe):
1. 5 firm back blows between shoulder blades
2. 5 abdominal thrusts (Heimlich): stand behind, hands above navel, quick inward-upward thrust
3. Alternate 5 back blows and 5 abdominal thrusts until relieved or unconscious
4. If unconscious: CPR

SEIZURE:
1. Do NOT restrain the person
2. Clear area of hard/sharp objects
3. Place in recovery position after convulsions stop
4. Time the seizure — call 112 if >5 minutes or repeated seizures
5. Do NOT put anything in the mouth
    """, "emergency", "heart attack,stroke,CPR,first aid,anaphylaxis,choking,seizure,emergency"),

    ("nutrition", "Nutrition and Diet Guide for Common Conditions", """
DIABETES DIET (Low Glycaemic Index):

FOODS TO EAT:
- Whole grains: brown rice, oats, whole wheat roti (low GI)
- Proteins: dal, legumes, paneer, eggs, fish, chicken (skinless)
- Vegetables: all non-starchy vegetables freely (leafy greens, brinjal, capsicum, bitter gourd)
- Fruits: guava, apple, pear, orange (small portions); avoid mango, banana, grapes
- Fats: olive oil, nuts (almonds, walnuts — 6-8/day), avocado
- Dairy: low-fat milk, curd (unsweetened)

FOODS TO AVOID/LIMIT:
- White rice, maida (refined flour), white bread
- Sugary drinks (soft drinks, packaged juices, flavoured milk)
- Sweets, mithai, desserts
- Deep fried foods
- Processed/packaged foods with added sugar

MEAL TIMING:
- 3 main meals + 2 small snacks (prevents blood sugar spikes)
- Never skip breakfast
- Eat dinner by 8 PM

HYPERTENSION DIET (DASH Diet):
- Low sodium: <2300 mg/day (<1500 mg for BP >140/90)
- Avoid: pickles, papads, processed meats, canned foods, restaurant food
- Potassium-rich: banana, potato, tomato, spinach (lowers BP naturally)
- Calcium: low-fat dairy, ragi
- Magnesium: nuts, seeds, leafy greens
- Alcohol limit: <2 units/day

HEART-HEALTHY DIET (Mediterranean):
- Olive oil as primary fat
- Fish 2-3 times/week (omega-3: salmon, sardine, mackerel)
- Nuts and seeds daily
- Abundant fruits and vegetables
- Whole grains, legumes
- Limit red meat to once/week
- Avoid: trans fats, processed foods, excess salt, sugar

KIDNEY DISEASE DIET (CKD):
- Protein restriction: 0.6-0.8 g/kg/day (slows progression)
- Potassium limit: avoid banana, tomato, potato, orange if potassium elevated
- Phosphorus limit: avoid cola drinks, processed cheese, dark bread
- Fluid restriction: if on dialysis or oedematous
- Low sodium: <2g/day

IRON DEFICIENCY DIET:
- Iron-rich: red meat, chicken liver, spinach, beetroot, dates, jaggery, lentils
- Vitamin C with iron foods: enhances absorption (lemon on dal, orange juice with meals)
- Avoid with iron: tea, coffee (within 1 hour), calcium supplements, antacids
    """, "nutrition", "diet,nutrition,diabetes diet,DASH diet,heart diet,kidney diet,iron"),

    ("mental_health", "Mental Health — Common Conditions and Support", """
DEPRESSION:

SYMPTOMS (PHQ-9 criteria — 5+ for 2 weeks):
- Depressed mood, feeling sad or empty nearly every day
- Loss of interest or pleasure in activities (anhedonia)
- Significant weight change or appetite disturbance
- Insomnia or hypersomnia
- Fatigue, loss of energy
- Feelings of worthlessness or excessive guilt
- Difficulty concentrating or making decisions
- Recurrent thoughts of death or suicidal ideation

TREATMENT:
- Psychotherapy: CBT (Cognitive Behavioural Therapy) — first line for mild-moderate
- Antidepressants: SSRIs (Escitalopram, Sertraline, Fluoxetine) — takes 4-6 weeks to work
- Combination: Therapy + medication for moderate-severe
- Lifestyle: Regular exercise (as effective as mild antidepressants), sleep hygiene, social connection
- Do NOT stop antidepressants without doctor guidance — withdrawal effects

ANXIETY DISORDERS:

GENERALISED ANXIETY DISORDER (GAD):
- Excessive, uncontrollable worry about everyday events
- Physical symptoms: muscle tension, headache, restlessness, poor sleep
- Treatment: CBT, SSRIs/SNRIs, Buspirone; Benzodiazepines only short-term

PANIC DISORDER:
- Recurrent unexpected panic attacks
- Attack symptoms: palpitations, sweating, trembling, shortness of breath,
  chest pain, dizziness, fear of dying or losing control
- Treatment: CBT (exposure therapy), SSRIs, breathing techniques

BREATHING TECHNIQUE FOR ANXIETY (4-7-8):
1. Inhale through nose for 4 counts
2. Hold breath for 7 counts
3. Exhale through mouth for 8 counts
4. Repeat 3-4 cycles

SCHIZOPHRENIA AND PSYCHOSIS:
- Positive symptoms: hallucinations, delusions, disorganised thinking
- Negative symptoms: flat affect, social withdrawal, reduced motivation
- Treatment: Antipsychotics (Risperidone, Olanzapine, Aripiprazole) + psychosocial support
- Always involve family; medication adherence is critical

SLEEP DISORDERS (INSOMNIA):
- Sleep hygiene: fixed sleep/wake time, dark cool room, no screens 1 hour before bed
- Stimulus control: bed only for sleep; get up if can't sleep in 20 minutes
- CBT-I: most effective long-term treatment
- Medications (short-term): Melatonin, Antihistamines, Benzodiazepines (risk of dependence)

WHEN TO SEEK IMMEDIATE HELP:
- Thoughts of suicide or self-harm → Call iCall: 9152987821 or Vandrevala Foundation: 1860-2662-345
- Psychosis (hearing voices, severe confusion)
- Unable to care for yourself
    """, "mental_health", "depression,anxiety,panic attack,sleep,mental health,CBT,antidepressants"),

    ("diseases", "Women's Health — PCOS, Pregnancy and Gynaecological Conditions", """
POLYCYSTIC OVARY SYNDROME (PCOS):

DIAGNOSTIC CRITERIA (Rotterdam — 2 of 3):
1. Irregular or absent periods (oligo/anovulation)
2. Clinical or biochemical hyperandrogenism (acne, hirsutism, elevated testosterone)
3. Polycystic ovaries on ultrasound (≥12 follicles per ovary or ovarian volume >10 mL)

ASSOCIATED CONDITIONS:
- Insulin resistance (in 70% of PCOS)
- Risk of Type 2 Diabetes (4x higher)
- Dyslipidaemia, hypertension
- Infertility (anovulation)
- Endometrial hyperplasia (risk of cancer if untreated)
- Depression and anxiety

TREATMENT:
Lifestyle (most important): 5-10% weight loss restores ovulation in many cases
Oral Contraceptive Pills: regulate cycle, reduce androgens, improve acne
Metformin: for insulin resistance, improve ovulation
Clomiphene/Letrozole: for ovulation induction (fertility)
Anti-androgens (Spironolactone): for hirsutism and acne

PREGNANCY COMPLICATIONS:
First Trimester:
- Morning sickness: small frequent meals, ginger tea, Vitamin B6
- Avoid: alcohol, smoking, raw fish, unpasteurised cheese, cat litter
- Folic acid 400 mcg/day: reduces neural tube defects (start 3 months before conception)

Gestational Diabetes:
- Diagnosed at 24-28 weeks (OGTT)
- Manage with: diet, exercise, insulin if needed
- Risk: large baby, C-section, neonatal hypoglycaemia

Hypertension in Pregnancy:
- Pre-eclampsia: BP >140/90 + proteinuria after 20 weeks
- Symptoms: headache, visual disturbance, epigastric pain
- EMERGENCY if severe: seizures = Eclampsia

MENOPAUSE:
- Natural cessation of menstrual cycles for 12 months (average age 51)
- Symptoms: hot flushes, night sweats, mood changes, insomnia, vaginal dryness
- Long-term effects: osteoporosis, cardiovascular risk increase
- Treatment: HRT (hormone replacement therapy), lifestyle modifications, calcium+Vit D
    """, "diseases", "PCOS,pregnancy,menopause,gynaecology,hormones,fertility"),

    ("diseases", "Kidney Disease and Urinary Conditions", """
CHRONIC KIDNEY DISEASE (CKD):

STAGING BY eGFR:
Stage 1: eGFR ≥90 (normal kidneys, other evidence of damage)
Stage 2: eGFR 60-89 (mildly reduced)
Stage 3a: eGFR 45-59 (mildly to moderately reduced)
Stage 3b: eGFR 30-44 (moderately to severely reduced)
Stage 4: eGFR 15-29 (severely reduced, prepare for renal replacement)
Stage 5: eGFR <15 (kidney failure, dialysis or transplant)

CAUSES:
- Diabetic nephropathy (most common in India)
- Hypertensive nephropathy
- Glomerulonephritis
- Polycystic kidney disease
- Recurrent UTIs, obstruction

MANAGEMENT:
- Control diabetes: HbA1c <7% (SGLT2 inhibitors: dapagliflozin nephroprotective)
- Control BP: target <130/80. ACE inhibitors/ARBs: reduce proteinuria (renin-protective)
- Diet: protein restriction, low potassium, low phosphorus, fluid restriction (advanced)
- Anaemia: EPO injections, iron supplementation
- Avoid nephrotoxic drugs: NSAIDs, aminoglycoside antibiotics, contrast dye

URINARY TRACT INFECTION (UTI):

SYMPTOMS:
- Burning on urination (dysuria)
- Frequency and urgency
- Cloudy or foul-smelling urine
- Lower abdominal pain
- Fever + flank pain = UPPER UTI (pyelonephritis) — more serious

TREATMENT:
- Uncomplicated UTI: Nitrofurantoin 100mg BD x 5 days or Trimethoprim 200mg BD x 3 days
- Complicated/Upper UTI: Ciprofloxacin 500mg BD x 7-14 days
- Drink 2-3 litres water daily
- Cranberry juice: modest preventive benefit
- Complete antibiotic course even if symptoms improve

KIDNEY STONES (UROLITHIASIS):
- Symptoms: severe colicky flank pain radiating to groin, haematuria (blood in urine)
- Most common: calcium oxalate stones
- Management: Analgesia (Diclofenac/Ketorolac), IV fluids, alpha blockers (Tamsulosin) to aid passage
- Surgery: ESWL or ureteroscopy for stones >5mm
- Prevention: high fluid intake (2-3L/day), low oxalate diet (avoid spinach, nuts, chocolate)
    """, "diseases", "CKD,kidney,UTI,kidney stones,nephrology,creatinine,dialysis"),
]


async def seed():
    conn = await asyncpg.connect(config.DATABASE_URL)

    print("Clearing existing data...")
    await conn.execute("DELETE FROM agent_logs")
    await conn.execute("DELETE FROM conversation_history")
    await conn.execute("DELETE FROM medical_records")
    await conn.execute("DELETE FROM appointments")
    await conn.execute("DELETE FROM medical_knowledge")
    await conn.execute("DELETE FROM patients")
    await conn.execute("DELETE FROM doctors")

    await conn.execute("ALTER SEQUENCE patients_id_seq RESTART WITH 1")
    await conn.execute("ALTER SEQUENCE doctors_id_seq RESTART WITH 1")
    await conn.execute("ALTER SEQUENCE appointments_id_seq RESTART WITH 1")
    await conn.execute("ALTER SEQUENCE medical_records_id_seq RESTART WITH 1")
    await conn.execute("ALTER SEQUENCE medical_knowledge_id_seq RESTART WITH 1")

    print("Seeding patients...")
    for p in PATIENTS:
        await conn.execute("""
            INSERT INTO patients
            (patient_id,full_name,date_of_birth,gender,blood_group,phone,email,
             address,emergency_contact,emergency_phone,allergies,chronic_conditions,status)
            VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11,$12,$13)
        """, *p)

    print("Seeding doctors...")
    for d in DOCTORS:
        await conn.execute("""
            INSERT INTO doctors
            (doctor_id,full_name,specialization,department,qualification,
             experience_years,phone,email,available_days,consultation_fee,status)
            VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11)
        """, *d)

    print("Seeding appointments...")
    for a in APPOINTMENTS:
        await conn.execute("""
            INSERT INTO appointments
            (appointment_id,patient_id,doctor_id,appointment_date,appointment_time,
             department,reason,status,notes)
            VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9)
        """, *a)

    print("Seeding medical records...")
    for r in RECORDS:
        vitals = r[8]
        await conn.execute("""
            INSERT INTO medical_records
            (record_id,patient_id,doctor_id,visit_date,diagnosis,symptoms,
             prescription,lab_results,vitals,follow_up_date,notes)
            VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10,$11)
        """, r[0],r[1],r[2],r[3],r[4],r[5],r[6],r[7],
             json.dumps(vitals),r[9],r[10])

    print("Seeding medical knowledge base...")
    for k in KNOWLEDGE_DOCS:
        await conn.execute("""
            INSERT INTO medical_knowledge (category, title, content, tags)
            VALUES ($1, $2, $3, $4)
        """, k[0], k[1], k[2], k[3])

    await conn.close()
    print(f"\n✅ Done!")
    print(f"   Patients    : {len(PATIENTS)}")
    print(f"   Doctors     : {len(DOCTORS)}")
    print(f"   Appointments: {len(APPOINTMENTS)}")
    print(f"   Records     : {len(RECORDS)}")
    print(f"   Knowledge   : {len(KNOWLEDGE_DOCS)} documents")

if __name__ == "__main__":
    asyncio.run(seed())