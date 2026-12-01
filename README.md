# Oncology Patient Pathway & Digital Touchpoints (CUF Case Study)

**Academic Research & Open-Source Clinical Workflow Framework**  
*Developed within the MSc in Digital Competencies in Health — NOVA School of Science and Technology (NOVA FCT), Portugal.*

---

## 🎯 Project Overview
Navigating an oncology diagnosis involves complex, multidisciplinary interactions across diagnostic imaging, pathology, tumor boards, systemic therapies, surgery, and survivorship care. Fragmented communication and manual handoffs often lead to delays in care and high cognitive load for patients.

This open-source repository provides a **standardized digital Oncology Patient Pathway**, modeled after integrated private healthcare workflows (such as the CUF Oncology network in Portugal), alongside structured data schemas and AI-assisted patient literacy tools.

### Key Objectives
1. **End-to-End Pathway Mapping:** Standardize the 7 core stages of the oncology patient journey, identifying bottlenecks and digital intervention opportunities.
2. **Interoperability & Data Structuring:** Provide open JSON/HL7 FHIR-aligned schemas for tracking clinical milestones (time-to-diagnosis, multidisciplinary tumor board decisions, treatment adherence).
3. **Patient Health Literacy & Navigation:** Develop structured, empathetic patient-facing communication templates and AI prompt frameworks to help patients prepare for consultations and understand treatment phases.

---

## 🗺️ The 7-Stage Oncology Clinical Pathway

| Stage | Clinical Phase | Key Stakeholders | Digital Touchpoints & Data Capture |
| :--- | :--- | :--- | :--- |
| **1. Suspicion & Entry** | Referral, screening, or symptomatic presentation | General Practitioner, Nurse Navigator | Digital triage, symptom intake forms, referral tracking |
| **2. Diagnostic Workup** | Lab tests, imaging (CT/MRI/PET), biopsy & pathology | Radiology, Pathology, Case Manager | Automated scheduling, turnaround time (TAT) alerts, structured pathology reports |
| **3. Staging & Tumor Board** | Multidisciplinary Team (MDT) case review & staging (TNM) | Medical Oncology, Surgery, Radiotherapy, Pathology | MDT decision-support dashboard, structured consensus documentation |
| **4. Shared Decision & Plan** | Diagnosis communication & personalized care plan | Oncologist, Nurse Navigator, Patient & Family | Digital care plan summary, plain-language educational materials, e-Consent |
| **5. Active Treatment** | Chemotherapy, immunotherapy, targeted therapy, surgery, or radiotherapy | Day Hospital Team, Clinical Pharmacy, Surgeons | Remote symptom monitoring (ePROs), toxicity alerts, medication adherence tracking |
| **6. Supportive & Palliative Care** | Psycho-oncology, nutrition, pain management, social support | Psycho-oncologist, Nutritionist, Palliative Team | Holistic distress screening, integrated multidisciplinary referrals |
| **7. Survivorship & Follow-up** | Post-treatment surveillance, rehabilitation & quality of life | Oncologist, Primary Care, Rehabilitation | Survivorship care plan, automated follow-up reminders, long-term ePROs |

---

## 🛠️ Planned Repository Structure & Deliverables

* `/docs/pathway-diagrams/` — Visual BPMN (Business Process Model and Notation) and Mermaid.js flowcharts of the oncology journey.
* `/schemas/fhir-oncology-milestones/` — Open data models mapping pathway events to HL7 FHIR resources (`CarePlan`, `DiagnosticReport`, `ClinicalImpression`, `Observation`).
* `/prompts/patient-literacy/` — Validated prompt engineering templates for translating complex clinical notes into accessible, compassionate Portuguese and English guidance.
* `/analytics/kpi-metrics/` — Python scripts for simulating and analyzing pathway efficiency (e.g., *Diagnosis-to-Treatment Interval*, *MDT Turnaround Time*).

---

## 🚀 How Claude AI is Integrated
Within this research project, **Claude** is utilized as a reasoning and prototyping engine to:
* Synthesize European oncology clinical guidelines (ESMO) and Portuguese healthcare quality standards.
* Generate and validate structured HL7 FHIR JSON templates for clinical milestones.
* Benchmark safe, accurate, and empathetic clinical communication tailored to Portuguese health literacy levels.

---

## 📄 License & Disclaimer
This project is licensed under the **MIT License** — open for researchers, healthcare informaticians, and clinical teams to adapt.  
*Disclaimer: This repository models generalized clinical workflows for academic research purposes at NOVA FCT and contains no real patient data or proprietary hospital systems.*
