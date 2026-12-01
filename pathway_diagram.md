# Visual Oncology Patient Pathway (CUF Model)

```mermaid
flowchart TD
    A[1. Suspicion & Referral<br/>GP / Screening / ER] --> B[2. Rapid Diagnostic Workup<br/>Imaging, Labs & Biopsy]
    B --> C{3. Multidisciplinary<br/>Tumor Board - MDT}
    C --> D[4. Shared Decision-Making<br/>Nurse Navigator + Oncologist]
    D --> E1[5a. Surgery]
    D --> E2[5b. Systemic Therapy<br/>Chemo / Immuno / Targeted]
    D --> E3[5c. Radiotherapy]
    E1 & E2 & E3 --> F[6. Continuous Supportive Care<br/>Nutrition, Psycho-oncology, ePROs]
    F --> G[7. Survivorship & Follow-up<br/>Long-term Surveillance]
