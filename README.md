# awesome-multimodal-medical-ai

A curated list of multimodal medical AI. Tools, agents, papers and datasets spanning medical imaging, clinical text/EHR, genomics, and multimodal fusion models.

**Open or closed** (datasets and platforms): 🟢 Open (direct download) · 🟡 Registration (closed until you create a free account or accept terms) · 🔴 Application (closed until a formal request, data use agreement or committee review is approved)

**Search the catalogue:** open [data/datasets.csv](data/datasets.csv) and type in the search box above the table, for example `ovarian`, `genomics` or `CC BY`. Each row has the condition, modalities, number of subjects, license, DOI and an `open_access` column (`yes`, `partial` or `no`).

## Contents

- [Datasets](#datasets)
  - [Population-Scale Biobanks](#population-scale-biobanks)
  - [Brain & Mental Health](#brain--mental-health)
  - [Cancer Imaging](#cancer-imaging)
    - [Gynecologic Cancer](#gynecologic-cancer)
    - [Breast Cancer](#breast-cancer)
    - [Brain Tumors](#brain-tumors)
    - [Lung Cancer](#lung-cancer)
    - [Abdominal & Urologic Cancer](#abdominal--urologic-cancer)
    - [Head & Neck and Other Cancers](#head--neck-and-other-cancers)
  - [Critical, Cardiac & Perioperative Care](#critical-cardiac--perioperative-care)
  - [COVID-19](#covid-19)
- [Repositories & Platforms](#repositories--platforms)
- [Libraries & Frameworks](#libraries--frameworks)
- [Tools](#tools)
- [Papers](#papers)
  - [Surveys & Field Overviews](#surveys--field-overviews)
  - [Generalist & Vision-Language Models](#generalist--vision-language-models)
  - [Domain Foundation Models](#domain-foundation-models)
  - [Multimodal Fusion for Clinical Prediction](#multimodal-fusion-for-clinical-prediction)
  - [Genomics & Multi-omics](#genomics--multi-omics)
  - [Radiology & Report Generation](#radiology--report-generation)
- [Find by Modality](#find-by-modality)
- [Contributing](#contributing)

## Datasets

Every row lists only what the source publishes openly, including for closed datasets. "Radiology and slides" counts come from the [Imaging Data Commons](https://portal.imaging.datacommons.cancer.gov/) index, release 26.

### Population-Scale Biobanks

<!-- BEGIN TABLE: Population-Scale Biobanks -->
| Dataset | Condition | Modalities | Subjects | License | Open or closed |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **[UK Biobank](https://www.ukbiobank.ac.uk/)**<br><sub>Genomics, biomarkers and EHR linkage with multi-organ imaging</sub> | General population | `MRI` `ultrasound` `DEXA` `genomics` `biomarkers` `EHR` | ~500,000<br><sub>100,000 imaged (target met 2025)</sub> | — | 🔴 Application<br><sub>access fee</sub> |
<!-- END TABLE -->

### Brain & Mental Health

<!-- BEGIN TABLE: Brain & Mental Health -->
| Dataset | Condition | Modalities | Subjects | License | Open or closed |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **[ABIDE](https://fcon_1000.projects.nitrc.org/indi/abide/)**<br><sub>Multi-site autism benchmark with rich phenotypic data</sub> | Autism | `rs-fMRI` `sMRI` `phenotype` | 1,112 (I)<br><sub>17 sites; ABIDE II adds 1,114 from 19 sites</sub> | — | 🟢 Open |
| **[ADNI](https://adni.loni.usc.edu/)**<br><sub>Longitudinal Alzheimer's biomarker cohort, running since 2004</sub> | Alzheimer's disease | `MRI` `PET` `genomics` `CSF/plasma` `cognitive` | Multi-phase cohort<br><sub>ADNI 1 / GO / 2 / 3 / 4</sub> | — | 🔴 Application<br><sub>DUA via LONI IDA</sub> |
| **[Cam-CAN](https://opendata.mrc-cbu.cam.ac.uk/projects/camcan/)**<br><sub>Adult lifespan sample pairing MRI with MEG and cognition</sub> | Healthy aging | `sMRI` `fMRI` `MEG` `cognitive` | ~700<br><sub>ages 18–87</sub> | — | 🔴 Application |
| **[COBRE](https://fcon_1000.projects.nitrc.org/indi/retro/cobre.html)**<br><sub>Compact schizophrenia classification baseline</sub> | Schizophrenia | `rs-fMRI` `sMRI` `phenotype` | 146<br><sub>72 patients / 74 controls</sub> | — | 🟢 Open |
| **[Healthy Brain Network](https://data.healthybrainnetwork.org/main.php)**<br><sub>Pediatric transdiagnostic biobank with deep phenotyping</sub> | Child and adolescent mental health | `MRI` `EEG` `eye-tracking` `actigraphy` `genomics` `clinical` | 10,000+ target<br><sub>ages 5–21; 3,000+ with EEG</sub> | — | 🔴 Application<br><sub>data use agreement</sub> |
| **[Human Connectome Project](https://www.humanconnectome.org/)**<br><sub>Reference maps of healthy brain connectivity</sub> | Healthy young adults | `sMRI` `fMRI` `dMRI` `MEG` `behavioral` `genomics` | 1,206<br><sub>7T and MEG for subsets</sub> | — | 🟡 Registration<br><sub>🔴 for family/genetic data</sub> |
<!-- END TABLE -->

### Cancer Imaging

Collections where the same patients have imaging plus pathology, molecular or outcome data. For everything else, browse [The Cancer Imaging Archive](#repositories--platforms) directly.

#### Gynecologic Cancer

<!-- BEGIN TABLE: Gynecologic Cancer -->
| Dataset | Condition | Modalities | Subjects | License | Open or closed |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **[CMB-OV](https://www.cancerimagingarchive.net/collection/cmb-ov/)**<br><sub>Longitudinal biobank cohort sampled during standard treatment</sub> | Ovarian cancer | `CT` `MRI` `pathology` `genomics` `clinical` | 48<br><sub>19 with both radiology and slides</sub> | CC BY 4.0 | 🟢 Open<br><sub>genomic and clinical data 🔴 via dbGaP</sub> |
| **[CPTAC-OV](https://www.cancerimagingarchive.net/collection/cptac-ov/)**<br><sub>Slides matched to proteogenomic profiles; no radiology</sub> | Ovarian cancer | `pathology` `genomics` `proteomics` `clinical` | 102<br><sub>222 slides</sub> | CC BY 4.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
| **[CPTAC-UCEC](https://www.cancerimagingarchive.net/collection/cptac-ucec/)**<br><sub>Radiology, slides and proteogenomics for the same endometrial cohort</sub> | Endometrial carcinoma | `CT` `MRI` `PET` `pathology` `genomics` `proteomics` | 250<br><sub>86 with both radiology and slides</sub> | CC BY 4.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
| **[Ovarian Bevacizumab Response](https://www.cancerimagingarchive.net/collection/ovarian-bevacizumab-response/)**<br><sub>Whole-slide images labelled with response to bevacizumab, plus serial CA-125</sub> | Ovarian cancer | `pathology` `CA-125` `treatment` `clinical` | 78<br><sub>288 slides</sub> | CC BY 4.0 | 🟢 Open |
| **[PTRC-HGSOC](https://www.cancerimagingarchive.net/collection/ptrc-hgsoc/)**<br><sub>Slides labelled as platinum sensitive or refractory, with matched proteogenomics</sub> | High-grade serous ovarian cancer | `pathology` `proteomics` `genomics` `clinical` | 158<br><sub>174 tumors, so split by patient</sub> | CC BY 4.0 | 🟢 Open<br><sub>sequencing 🔴 via dbGaP</sub> |
| **[TCGA-CESC](https://www.cancerimagingarchive.net/collection/tcga-cesc/)**<br><sub>Cervical cancer MRI linked to slides and genomics</sub> | Cervical cancer | `MRI` `pathology` `genomics` `clinical` | 54<br><sub>all with slides; 307 in the slide cohort</sub> | CC BY 3.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
| **[TCGA-OV](https://www.cancerimagingarchive.net/collection/tcga-ov/)**<br><sub>CT paired with slides, genomics and survival</sub> | Ovarian serous cystadenocarcinoma | `CT` `MRI` `pathology` `genomics` `clinical` | 143<br><sub>142 with both radiology and slides</sub> | CC BY 3.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
| **[TCGA-UCEC](https://www.cancerimagingarchive.net/collection/tcga-ucec/)**<br><sub>Radiology subset of the TCGA endometrial cohort</sub> | Endometrial carcinoma | `CT` `MRI` `PET` `pathology` `genomics` `clinical` | 65<br><sub>all with slides; 560 in the slide cohort</sub> | CC BY 3.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
<!-- END TABLE -->

#### Breast Cancer

<!-- BEGIN TABLE: Breast Cancer -->
| Dataset | Condition | Modalities | Subjects | License | Open or closed |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **[Breast-Lesions-USG](https://www.cancerimagingarchive.net/collection/breast-lesions-usg/)**<br><sub>Ultrasound with BI-RADS descriptors, symptoms and biopsy or follow-up confirmation</sub> | Breast lesions, benign and malignant | `ultrasound` `segmentation` `BI-RADS` `clinical` | 256<br><sub>266 segmented lesions</sub> | CC BY 4.0 | 🟢 Open |
| **[CMB-BRCA](https://www.cancerimagingarchive.net/collection/cmb-brca/)**<br><sub>Longitudinal biobank cohort sampled during standard treatment</sub> | Invasive breast carcinoma | `MRI` `CT` `mammography` `pathology` `genomics` `clinical` | 101<br><sub>41 with both radiology and slides</sub> | CC BY 4.0 | 🟢 Open<br><sub>genomic and clinical data 🔴 via dbGaP</sub> |
| **[Duke-Breast-Cancer-MRI](https://www.cancerimagingarchive.net/collection/duke-breast-cancer-mri/)**<br><sub>Preoperative MRI with receptor status, treatment and recurrence follow-up</sub> | Invasive breast cancer | `MRI` `radiomics` `molecular markers` `treatment` `clinical` | 922 | CC BY-NC 4.0 | 🟢 Open |
| **[EA1141](https://www.cancerimagingarchive.net/collection/ea1141/)**<br><sub>Trial data comparing abbreviated MRI with digital tomosynthesis in the same women</sub> | Screening of women with dense breasts | `MRI` `mammography` `CT` `clinical` | 500<br><sub>of 1,516 randomized</sub> | CC BY 4.0 | 🟢 Open |
| **[HER2 tumor ROIs](https://www.cancerimagingarchive.net/collection/her2-tumor-rois/)**<br><sub>Annotated slides for predicting HER2 status and trastuzumab response</sub> | HER2-positive and negative breast cancer | `pathology` `molecular markers` `clinical` | 273<br><sub>clinical data for 85</sub> | CC BY 4.0 | 🟢 Open |
| **[ISPY2](https://www.cancerimagingarchive.net/collection/ispy2/)**<br><sub>Serial MRI during neoadjuvant chemotherapy with pathologic response as outcome</sub> | Locally advanced breast cancer | `MRI` `segmentation` `molecular markers` `treatment` `clinical` | 719<br><sub>4 MRI exams per patient by protocol</sub> | CC BY 4.0 | 🟢 Open |
| **[TCGA-BRCA](https://www.cancerimagingarchive.net/collection/tcga-brca/)**<br><sub>Radiology subset of the TCGA breast cohort</sub> | Breast cancer | `MRI` `mammography` `pathology` `genomics` `clinical` | 139<br><sub>all with slides; 1,098 in the slide cohort</sub> | CC BY 3.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
<!-- END TABLE -->

#### Brain Tumors

<!-- BEGIN TABLE: Brain Tumors -->
| Dataset | Condition | Modalities | Subjects | License | Open or closed |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **[Brain-Mets-Lung-MRI-Path-Segs](https://www.cancerimagingarchive.net/collection/brain-mets-lung-mri-path-segs/)**<br><sub>Preoperative MRI matched to slides of the same metastasis</sub> | Brain metastasis from lung cancer | `MRI` `pathology` `segmentation` `molecular markers` `clinical` | 103<br><sub>111 cases, MRI matched to slides</sub> | CC BY 4.0 | 🟢 Open |
| **[CPTAC-GBM](https://www.cancerimagingarchive.net/collection/cptac-gbm/)**<br><sub>Slides and proteogenomics open, with radiology behind an access request</sub> | Glioblastoma | `MRI` `CT` `pathology` `genomics` `proteomics` `clinical` | 200<br><sub>70 with radiology</sub> | CC BY 4.0 (slides) | 🔴 Application<br><sub>radiology closed; slides 🟢</sub> |
| **[TCGA-GBM](https://www.cancerimagingarchive.net/collection/tcga-gbm/)**<br><sub>Radiology of the TCGA glioblastoma cohort, linked to genomics</sub> | Glioblastoma | `MRI` `CT` `pathology` `genomics` `clinical` | 262 | NIH controlled access (radiology) | 🔴 Application<br><sub>radiology closed; slides 🟢</sub> |
| **[UCSF-PDGM](https://www.cancerimagingarchive.net/collection/ucsf-pdgm/)**<br><sub>Standardized 3T protocol with IDH status, MGMT methylation and survival</sub> | Diffuse glioma | `MRI` `segmentation` `molecular markers` `clinical` | 495 | CC BY 4.0 | 🟢 Open |
| **[UPENN-GBM](https://www.cancerimagingarchive.net/collection/upenn-gbm/)**<br><sub>Multiparametric MRI with survival, and mapped histology for a subset</sub> | Glioblastoma | `MRI` `pathology` `radiomics` `molecular markers` `clinical` | 630<br><sub>34 with slides</sub> | CC BY 4.0 | 🟢 Open |
| **[UTSW-Glioma](https://www.cancerimagingarchive.net/collection/utsw-glioma/)**<br><sub>MRI with IDH, 1p/19q and MGMT status for non-invasive molecular prediction</sub> | Glioma | `MRI` `segmentation` `molecular markers` `clinical` | 625 | CC BY 4.0 | 🟢 Open |
<!-- END TABLE -->

#### Lung Cancer

<!-- BEGIN TABLE: Lung Cancer -->
| Dataset | Condition | Modalities | Subjects | License | Open or closed |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **[CMB-LCA](https://www.cancerimagingarchive.net/collection/cmb-lca/)**<br><sub>Longitudinal biobank cohort sampled during standard treatment</sub> | Lung cancer | `CT` `PET` `MRI` `pathology` `genomics` `clinical` | 209<br><sub>111 with both radiology and slides</sub> | CC BY 4.0 | 🟢 Open<br><sub>head images, genomic and clinical data 🔴</sub> |
| **[CPTAC-LSCC](https://www.cancerimagingarchive.net/collection/cptac-lscc/)**<br><sub>Slides and proteogenomics, with radiology for a subset</sub> | Lung squamous cell carcinoma | `CT` `PET` `pathology` `genomics` `proteomics` `clinical` | 212<br><sub>36 with both radiology and slides</sub> | CC BY 4.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
| **[CPTAC-LUAD](https://www.cancerimagingarchive.net/collection/cptac-luad/)**<br><sub>Slides and proteogenomics, with radiology for a subset</sub> | Lung adenocarcinoma | `CT` `PET` `pathology` `genomics` `proteomics` `clinical` | 244<br><sub>38 with both radiology and slides</sub> | CC BY 4.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
| **[NLST](https://www.cancerimagingarchive.net/collection/nlst/)**<br><sub>Screening trial CT with smoking history, diagnosis and mortality</sub> | Lung cancer screening | `CT` `pathology` `clinical` | 26,254<br><sub>slides for 451</sub> | CC BY 4.0 | 🟢 Open |
| **[NSCLC Radiogenomics](https://www.cancerimagingarchive.net/collection/nsclc-radiogenomics/)**<br><sub>CT and PET paired with mutations, RNA-seq and survival</sub> | Non-small cell lung cancer | `CT` `PET` `segmentation` `RNA-seq` `mutations` `clinical` | 211 | CC BY 3.0 | 🟢 Open |
<!-- END TABLE -->

#### Abdominal & Urologic Cancer

<!-- BEGIN TABLE: Abdominal & Urologic Cancer -->
| Dataset | Condition | Modalities | Subjects | License | Open or closed |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **[CMB-CRC](https://www.cancerimagingarchive.net/collection/cmb-crc/)**<br><sub>Longitudinal biobank cohort sampled during standard treatment</sub> | Colorectal cancer | `CT` `PET` `MRI` `pathology` `genomics` `clinical` | 102<br><sub>52 with both radiology and slides</sub> | CC BY 4.0 | 🟢 Open<br><sub>head images, genomic and clinical data 🔴</sub> |
| **[CPTAC-CCRCC](https://www.cancerimagingarchive.net/collection/cptac-ccrcc/)**<br><sub>Clear cell and rare kidney tumors with slides and proteogenomics</sub> | Kidney cancer | `CT` `MRI` `pathology` `genomics` `proteomics` `clinical` | 262<br><sub>60 with both radiology and slides</sub> | CC BY 4.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
| **[CPTAC-PDA](https://www.cancerimagingarchive.net/collection/cptac-pda/)**<br><sub>Pancreatic radiology, slides and proteogenomics</sub> | Pancreatic ductal adenocarcinoma | `CT` `MRI` `pathology` `genomics` `proteomics` `clinical` | 168<br><sub>83 with both radiology and slides</sub> | CC BY 4.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
| **[HCC-TACE-Seg](https://www.cancerimagingarchive.net/collection/hcc-tace-seg/)**<br><sub>CT before and after chemoembolization, with time to progression and survival</sub> | Hepatocellular carcinoma | `CT` `segmentation` `lab markers` `treatment` `clinical` | 105 | CC BY 4.0 | 🟢 Open |
| **[TCGA-BLCA](https://www.cancerimagingarchive.net/collection/tcga-blca/)**<br><sub>Radiology subset of the TCGA bladder cohort</sub> | Bladder cancer | `CT` `MRI` `pathology` `genomics` `clinical` | 120<br><sub>all with slides; 412 in the slide cohort</sub> | CC BY 3.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
| **[TCGA-KIRC](https://www.cancerimagingarchive.net/collection/tcga-kirc/)**<br><sub>Largest TCGA cohort with radiology, slides and genomics in the same patients</sub> | Clear cell renal carcinoma | `CT` `MRI` `pathology` `genomics` `clinical` | 267<br><sub>all with slides; 537 in the slide cohort</sub> | CC BY 3.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
| **[TCGA-LIHC](https://www.cancerimagingarchive.net/collection/tcga-lihc/)**<br><sub>Radiology subset of the TCGA liver cohort</sub> | Hepatocellular carcinoma | `CT` `MRI` `PET` `pathology` `genomics` `clinical` | 97<br><sub>all with slides; 377 in the slide cohort</sub> | CC BY 3.0 | 🟢 Open<br><sub>raw sequencing 🔴 via dbGaP</sub> |
<!-- END TABLE -->

#### Head & Neck and Other Cancers

<!-- BEGIN TABLE: Head & Neck and Other Cancers -->
| Dataset | Condition | Modalities | Subjects | License | Open or closed |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **[FHCC-PTRC-Melanoma](https://www.cancerimagingarchive.net/collection/fhcc-ptrc-melanoma/)**<br><sub>Pretreatment samples from patients who received immune checkpoint inhibitors</sub> | Metastatic melanoma | `pathology` `proteomics` `genomics` `treatment` `clinical` | 207<br><sub>208 specimens</sub> | CC BY 4.0 | 🟢 Open<br><sub>sequencing 🔴 via dbGaP</sub> |
| **[HANCOCK](https://www.cancerimagingarchive.net/collection/hancock/)**<br><sub>Slides, blood tests, surgery reports and follow-up from a single center</sub> | Head and neck squamous cell carcinoma | `pathology` `immunohistochemistry` `lab values` `surgery reports` `clinical` | 763<br><sub>about 92% have whole-slide images</sub> | CC BY 4.0 | 🟢 Open<br><sub>clinical and text files hosted outside TCIA</sub> |
| **[RADCURE](https://www.cancerimagingarchive.net/collection/radcure/)**<br><sub>Radiotherapy planning CT with treatment data and 5 years of median follow-up</sub> | Head and neck cancer | `CT` `radiotherapy contours` `treatment` `clinical` | 3,346 | CC BY 4.0 (clinical data) | 🔴 Application<br><sub>images closed; clinical data 🟢</sub> |
<!-- END TABLE -->

### Critical, Cardiac & Perioperative Care

<!-- BEGIN TABLE: Critical, Cardiac & Perioperative Care -->
| Dataset | Condition | Modalities | Subjects | License | Open or closed |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **[CheXchoNet](https://physionet.org/content/chexchonet/1.0.0/)**<br><sub>Chest X-rays labelled from paired echocardiograms instead of radiology reports</sub> | Structural heart disease | `chest X-ray` `echo labels` `demographics` | 24,689<br><sub>71,589 chest X-rays</sub> | PhysioNet Restricted Health Data License 1.5.0 | 🟡 Registration<br><sub>sign the DUA</sub> |
| **[EchoNext](https://physionet.org/content/echonext/1.1.1/)**<br><sub>12-lead ECGs labelled from echocardiography, including significant valve disease</sub> | Structural heart disease | `ECG` `echo labels` `demographics` | 100,000 ECGs | PhysioNet Restricted Health Data License 1.5.0 | 🟡 Registration<br><sub>sign the DUA</sub> |
| **[INSPIRE](https://physionet.org/content/inspire/1.4.2/)**<br><sub>Perioperative records from South Korea with in-hospital death and length of stay</sub> | Surgery under anesthesia | `EHR` `vital signs` `lab values` `medication` | ~130,000 cases | Korea Credentialed Health Data License 1.0.0 | 🔴 Application<br><sub>credentialing, training and DUA</sub> |
| **[MC-MED](https://physionet.org/content/mc-med/1.0.1/)**<br><sub>Continuous emergency monitoring synchronized with the clinical record</sub> | Emergency care | `ECG` `PPG` `respiration` `vital signs` `EHR` `reports` | 118,385 visits<br><sub>2020–2022</sub> | PhysioNet Credentialed Health Data License 1.5.0 | 🔴 Application<br><sub>credentialing, training and DUA</sub> |
| **[MIMIC-CXR](https://physionet.org/content/mimic-cxr/2.1.0/)**<br><sub>Reference set for report generation, linkable to MIMIC-IV</sub> | Emergency and hospital care | `chest X-ray` `radiology reports` | 227,835 studies<br><sub>377,110 images</sub> | PhysioNet Credentialed Health Data License 1.5.0 | 🔴 Application<br><sub>credentialing, training and DUA</sub> |
| **[MIMIC-IV](https://physionet.org/content/mimiciv/3.1/)**<br><sub>Hub that the MIMIC notes, X-ray, ECG and echo modules link to</sub> | Critical and emergency care | `EHR` `lab values` `medication` `vital signs` | 65,000+ ICU patients<br><sub>200,000+ emergency patients</sub> | PhysioNet Credentialed Health Data License 1.5.0 | 🔴 Application<br><sub>credentialing, training and DUA</sub> |
| **[MIMIC-IV-ECG](https://physionet.org/content/mimic-iv-ecg/1.0/)**<br><sub>Open 12-lead ECGs, linkable to MIMIC-IV records</sub> | Critical and emergency care | `ECG` `EHR linkage` | ~160,000<br><sub>~800,000 ECGs</sub> | ODbL 1.0 | 🟢 Open<br><sub>linked MIMIC-IV records 🔴</sub> |
| **[MIMIC-IV-Echo](https://physionet.org/content/mimic-iv-echo/1.0.1/)**<br><sub>Echo videos and structured measurements, including valve morphology and function</sub> | Cardiology | `echocardiography` `echo measurements` `EHR linkage` | 91,372<br><sub>206,488 studies with measurements</sub> | PhysioNet Credentialed Health Data License 1.5.0 | 🔴 Application<br><sub>credentialing, training and DUA</sub> |
| **[MIMIC-IV-Note](https://physionet.org/content/mimic-iv-note/2.2/)**<br><sub>Free-text notes, linkable to MIMIC-IV records</sub> | Critical and emergency care | `discharge summaries` `radiology reports` `EHR linkage` | 237,427<br><sub>331,794 summaries; 2.3M radiology reports</sub> | PhysioNet Credentialed Health Data License 1.5.0 | 🔴 Application<br><sub>credentialing, training and DUA</sub> |
| **[MUSIC](https://physionet.org/content/music-sudden-cardiac-death/1.0.1/)**<br><sub>Multicenter cohort with sudden cardiac death and pump failure death as outcomes</sub> | Chronic heart failure | `ECG` `Holter ECG` `chest X-ray` `echocardiography` `lab values` `clinical` | 992<br><sub>median follow-up 44 months</sub> | ODbL 1.0 | 🟢 Open |
| **[Symile-MIMIC](https://physionet.org/content/symile-mimic/1.0.0/)**<br><sub>Ready-made three-way pairing with patient-level splits</sub> | Hospital admissions | `chest X-ray` `ECG` `lab values` | 11,622 admissions | PhysioNet Credentialed Health Data License 1.5.0 | 🔴 Application<br><sub>credentialing, training and DUA</sub> |
| **[VitalDB](https://physionet.org/content/vitaldb/1.0.0/)**<br><sub>High-resolution intraoperative monitoring linked to perioperative data</sub> | Surgery under anesthesia | `ECG` `waveforms` `vital signs` `lab values` `clinical` | 6,388 cases<br><sub>486,451 data tracks</sub> | CC BY 4.0 | 🟢 Open |
<!-- END TABLE -->

### COVID-19

<!-- BEGIN TABLE: COVID-19 -->
| Dataset | Condition | Modalities | Subjects | License | Open or closed |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **[COVID Data for Shared Learning](https://physionet.org/content/covid-data-shared-learning/1.0.0/)**<br><sub>Hospital records and imaging from the HM Hospitales group in Spain</sub> | COVID-19 | `X-ray` `CT` `EHR` `treatment` `demographics` | 4,479 | PhysioNet Contributor Review Health Data License 1.5.0 | 🔴 Application<br><sub>request reviewed by the authors</sub> |
| **[COVID-19-NY-SBU](https://www.cancerimagingarchive.net/collection/covid-19-ny-sbu/)**<br><sub>Imaging with hospital records mapped to the OMOP Common Data Model</sub> | COVID-19 | `X-ray` `CT` `MRI` `lab values` `treatment` `clinical` | 1,384 | CC BY 4.0 | 🟢 Open |
<!-- END TABLE -->

## Repositories & Platforms

Aggregators worth browsing directly. Several datasets above are distributed through them.

<!-- BEGIN TABLE: Repositories & Platforms -->
| Dataset | Condition | Modalities | Subjects | License | Open or closed |
| :-- | :-- | :-- | :-- | :-- | :-- |
| **[1000 Functional Connectomes / INDI](https://fcon_1000.projects.nitrc.org/)**<br><sub>Umbrella initiative for open rs-fMRI sharing</sub> | Brain and mental health | `rs-fMRI` `sMRI` `DTI` `phenotype` | 1,200+ datasets<br><sub>33 sites; hosts ABIDE, COBRE, ADHD-200, CoRR</sub> | — | 🟢 Open |
| **[OpenNeuro](https://openneuro.org/)**<br><sub>BIDS-validated sharing for imaging and neurophysiology</sub> | Neuroscience | `MRI` `PET` `MEG` `EEG` `iEEG` | Versioned public datasets<br><sub>browser, CLI or S3 download</sub> | — | 🟢 Open<br><sub>most datasets CC0</sub> |
| **[PhysioNet](https://physionet.org/)**<br><sub>Physiological signals, clinical records and linked imaging, including the MIMIC family</sub> | Critical care, cardiology and more | `ECG` `EEG` `waveforms` `imaging` `notes` `EHR` | 514 databases and challenges<br><sub>latest versions; 275 open, 239 closed</sub> | — | 🟢 Open<br><sub>🔴 credentialed tier</sub> |
| **[The Cancer Imaging Archive](https://www.cancerimagingarchive.net/)**<br><sub>De-identified cancer imaging linked to clinical and genomic data</sub> | Cancer | `CT` `MRI` `PET` `pathology` `genomics` `clinical` | 239 collections<br><sub>browse by cancer type and data type</sub> | — | 🟢 Open<br><sub>🔴 images that show the face</sub> |
<!-- END TABLE -->

## Libraries & Frameworks

Code you import into your own pipeline.

| Library | Modalities | Built on | License |
| :-- | :-- | :-- | :-- |
| **[CLAM](https://github.com/mahmoodlab/CLAM)**<br><sub>Weakly-supervised attention-MIL for whole-slide classification from slide-level labels</sub> | `pathology` | PyTorch | GPLv3 |
| **[MedCAT](https://github.com/CogStack/MedCAT)**<br><sub>Extracts clinical concepts from free text and links them to SNOMED-CT or UMLS</sub> | `clinical notes` | spaCy | Elastic 2.0<br><sub>not an OSI licence</sub> |
| **[medspaCy](https://github.com/medspacy/medspacy)**<br><sub>spaCy components for clinical text: sectioning, context and negation detection</sub> | `clinical notes` | spaCy | MIT |
| **[MONAI](https://monai.io/)**<br><sub>The default framework for medical imaging deep learning (NVIDIA, NIH, KCL)</sub> | `MRI` `CT` `PET` `pathology` | PyTorch | Apache-2.0 |
| **[nnU-Net](https://github.com/MIC-DKFZ/nnUNet)**<br><sub>Self-configuring segmentation that adapts to a new dataset without manual tuning</sub> | `MRI` `CT` | PyTorch | Apache-2.0 |
| **[PyHealth](https://github.com/sunlabuiuc/PyHealth)**<br><sub>Makes no datatype assumption, so signals, notes, labs, codes and images combine in one pipeline</sub> | `EHR` `signals` `notes` `imaging` `codes` | PyTorch | MIT |
| **[TIAToolbox](https://github.com/TissueImageAnalytics/tiatoolbox)**<br><sub>End-to-end whole-slide pipelines: reading, stain normalization, segmentation, inference</sub> | `pathology` | PyTorch | BSD-3-Clause |
| **[TorchIO](https://github.com/TorchIO-project/torchio)**<br><sub>3D preprocessing, augmentation and patch sampling for volumetric medical images</sub> | `MRI` `CT` | PyTorch | Apache-2.0 |

## Tools

Applications you run, rather than libraries you import. Together they cover the annotation loop that produces training data.

| Tool | Modalities | Highlights | License |
| :-- | :-- | :-- | :-- |
| **[3D Slicer](https://www.slicer.org/)**<br><sub>Desktop platform for medical image analysis and visualization</sub> | `MRI` `CT` `PET` `DICOM` | Segmentation, registration, 3D rendering<br><sub>large extension ecosystem</sub> | BSD-style |
| **[MONAI Label](https://github.com/Project-MONAI/MONAILabel)**<br><sub>AI-in-the-loop annotation server that learns from the labels you make</sub> | `MRI` `CT` `pathology` | Plugs into 3D Slicer, OHIF and QuPath<br><sub>the connective tissue between the other three</sub> | Apache-2.0 |
| **[OHIF Viewer](https://github.com/OHIF/Viewers)**<br><sub>Zero-footprint web DICOM viewer and application framework</sub> | `DICOM` | Runs in the browser<br><sub>connects to a DICOMweb server</sub> | MIT |
| **[QuPath](https://qupath.github.io/)**<br><sub>Reference open-source application for whole-slide image analysis</sub> | `pathology` | Scriptable and batchable<br><sub>6,000+ citations</sub> | GPLv3 |

## Papers

Grouped by subfield, newest first within each group. `Code` links to official weights or implementation where one exists.

### Surveys & Field Overviews

Start here if you are new to the field.

| Paper | Modalities | Venue | Code |
| :-- | :-- | :-- | :-- |
| **[Multimodal Foundation Models for Medical Imaging](https://www.medrxiv.org/content/10.1101/2024.10.23.24316003v1.full)**<br><sub>Systematic review plus practical implementation guidelines</sub> | `imaging` `text` | medRxiv 2024 | — |
| **[Foundation models for generalist medical artificial intelligence](https://www.nature.com/articles/s41586-023-05881-4)**<br><sub>Moor et al. set out the GMAI paradigm: one model flexibly interpreting many modality combinations</sub> | `imaging` `EHR` `labs` `genomics` `text` | Nature 2023 | — |
| **[Multimodal biomedical AI](https://doi.org/10.1038/s41591-022-01981-2)**<br><sub>Acosta et al., the survey that defined the field and still the best map of it</sub> | `imaging` `EHR` `genomics` `wearables` | Nature Medicine 2022 | — |

### Generalist & Vision-Language Models

| Paper | Modalities | Venue | Code |
| :-- | :-- | :-- | :-- |
| **[Towards Generalist Biomedical AI](https://arxiv.org/abs/2307.14334)**<br><sub>Med-PaLM M handles clinical text, imaging and genomics in one model without per-task finetuning</sub> | `imaging` `text` `genomics` | arXiv 2023 | — |
| **[LLaVA-Med](https://arxiv.org/abs/2306.00890)**<br><sub>Curates instruction-following data from PubMed to adapt LLaVA to biomedicine in under a day</sub> | `imaging` `text` | NeurIPS 2023 | [microsoft/LLaVA-Med](https://github.com/microsoft/LLaVA-Med) |
| **[BiomedCLIP](https://arxiv.org/abs/2303.00915)**<br><sub>Contrastive pretraining on 15M figure-caption pairs scraped from PubMed</sub> | `imaging` `text` | NEJM AI 2025<br><sub>arXiv 2023</sub> | — |

### Domain Foundation Models

| Paper | Modalities | Venue | Code |
| :-- | :-- | :-- | :-- |
| **[Virchow](https://www.nature.com/articles/s41591-024-03141-0)**<br><sub>Clinical-grade pathology model aimed specifically at rare cancer detection</sub> | `pathology` | Nature Medicine 2024 | — |
| **[UNI](https://www.nature.com/articles/s41591-024-02857-3)**<br><sub>Self-supervised on 100M images from 100k+ slides, with no organ, grade or molecular labels</sub> | `pathology` | Nature Medicine 2024 | [mahmoodlab/UNI](https://github.com/mahmoodlab/UNI) |
| **[CONCH](https://www.nature.com/articles/s41591-024-02856-4)**<br><sub>Vision-language pathology model, so a pathologist can search slides by describing a morphology</sub> | `pathology` `text` | Nature Medicine 2024 | [mahmoodlab/CONCH](https://github.com/mahmoodlab/CONCH) |
| **[RETFound](https://www.nature.com/articles/s41586-023-06555-x)**<br><sub>Retinal images predicting systemic disease, including heart failure and myocardial infarction</sub> | `retinal imaging` | Nature 2023 | [openmedlab/RETFound_MAE](https://github.com/openmedlab/RETFound_MAE) |

### Multimodal Fusion for Clinical Prediction

| Paper | Modalities | Venue | Code |
| :-- | :-- | :-- | :-- |
| **[HAIM](https://www.nature.com/articles/s41746-022-00689-4)**<br><sub>Trains 14,324 models across every combination of four modalities, so it measures what fusion buys (6–33% over single-source) rather than asserting it</sub> | `chest X-ray` `EHR tabular` `time-series` `clinical notes` | npj Digital Medicine 2022 | [lrsoenksen/HAIM](https://github.com/lrsoenksen/HAIM) |
| **[MedFuse](https://arxiv.org/abs/2207.07027)**<br><sub>Tackles the asynchronous, missing-modality reality of clinical data instead of assuming paired inputs</sub> | `chest X-ray` `EHR time-series` | MLHC 2022 | [nyuad-cai/MedFuse](https://github.com/nyuad-cai/MedFuse) |
| **[PORPOISE](https://www.cell.com/cancer-cell/fulltext/S1535-6108%2822%2900317-8)**<br><sub>Pan-cancer survival from whole-slide images fused with molecular profiles, with interpretability</sub> | `pathology` `genomics` `transcriptomics` | Cancer Cell 2022 | [mahmoodlab/PORPOISE](https://github.com/mahmoodlab/PORPOISE) |
| **[MCAT](https://openaccess.thecvf.com/content/ICCV2021/html/Chen_Multimodal_Co-Attention_Transformer_for_Survival_Prediction_in_Gigapixel_Whole_Slide_ICCV_2021_paper.html)**<br><sub>Co-attention between histology and omic tokens for gigapixel survival prediction</sub> | `pathology` `genomics` | ICCV 2021 | — |
| **[Pathomic Fusion](https://arxiv.org/abs/1912.08937)**<br><sub>Kronecker-product fusion with gated attention; the early interpretable baseline the later work builds on</sub> | `pathology` `genomics` `transcriptomics` | IEEE TMI 2020<br><sub>print issue 2022</sub> | [mahmoodlab/PathomicFusion](https://github.com/mahmoodlab/PathomicFusion) |

### Genomics & Multi-omics

| Paper | Modalities | Venue | Code |
| :-- | :-- | :-- | :-- |
| **[A technical review of multi-omics data integration methods](https://academic.oup.com/bib/article/26/4/bbaf355/8220754)**<br><sub>Traces the path from classical statistics to deep generative approaches</sub> | `multi-omics` | Briefings in Bioinformatics 2025 | — |
| **[Multimodal deep learning for single-cell multi-omics integration](https://academic.oup.com/bib/article/24/5/bbad313/7256792)**<br><sub>Review focused on the single-cell case, where modalities are hardest to align</sub> | `single-cell` `multi-omics` | Briefings in Bioinformatics 2023 | — |
| **[Multi-omics integration through deep learning for disease diagnosis and prognosis](https://www.frontiersin.org/journals/genetics/articles/10.3389/fgene.2023.1199087/full)**<br><sub>Review organized by clinical use rather than by architecture</sub> | `multi-omics` `clinical` | Frontiers in Genetics 2023 | — |

### Radiology & Report Generation

| Paper | Modalities | Venue | Code |
| :-- | :-- | :-- | :-- |
| **[MAIRA-2](https://arxiv.org/abs/2406.04449)**<br><sub>Localizes each finding on the image instead of only describing it, and ships RadFact for sentence-level evaluation</sub> | `chest X-ray` `text` `localization` | arXiv 2024 | [microsoft/maira-2](https://huggingface.co/microsoft/maira-2)<br><sub>weights</sub> |
| **[LLaVA-Rad](https://arxiv.org/abs/2403.08002)**<br><sub>Deliberately lightweight and open-access, with automated report evaluation</sub> | `chest X-ray` `text` | arXiv 2024 | — |
| **[RadFM](https://arxiv.org/abs/2308.02463)**<br><sub>Handles 2D and 3D scans, multi-image inputs and interleaved vision-language cases</sub> | `CT` `MRI` `X-ray` `text` | arXiv 2023 | — |
| **[CheXzero](https://www.nature.com/articles/s41551-022-00936-9)**<br><sub>Expert-level zero-shot pathology detection learned from unannotated reports alone</sub> | `chest X-ray` `text` | Nature BME 2022 | [rajpurkarlab/CheXzero](https://github.com/rajpurkarlab/CheXzero) |

## Find by Modality

Starting points by data type. For any other combination, search [data/datasets.csv](data/datasets.csv). Libraries and tools carry their own modality tags, and papers are already grouped by subfield above.

- **Radiology and pathology in the same patients:** [TCGA-KIRC](#abdominal--urologic-cancer) · [TCGA-OV](#gynecologic-cancer) · [TCGA-BRCA](#breast-cancer) · [CMB-LCA](#lung-cancer) · [Brain-Mets-Lung-MRI-Path-Segs](#brain-tumors) · [CPTAC-UCEC](#gynecologic-cancer) · [CPTAC-PDA](#abdominal--urologic-cancer)
- **Proteomics:** [CPTAC-OV](#gynecologic-cancer) · [CPTAC-UCEC](#gynecologic-cancer) · [PTRC-HGSOC](#gynecologic-cancer) · [CPTAC-GBM](#brain-tumors) · [CPTAC-LSCC](#lung-cancer) · [CPTAC-LUAD](#lung-cancer) · [CPTAC-CCRCC](#abdominal--urologic-cancer) · [CPTAC-PDA](#abdominal--urologic-cancer) · [FHCC-PTRC-Melanoma](#head--neck-and-other-cancers)
- **Genomics:** [ADNI](#brain--mental-health) · [Healthy Brain Network](#brain--mental-health) · [Human Connectome Project](#brain--mental-health) · [UK Biobank](#population-scale-biobanks) · [NSCLC Radiogenomics](#lung-cancer) · [TCGA, CPTAC and CMB collections](#cancer-imaging)
- **Treatment response as outcome:** [Ovarian Bevacizumab Response](#gynecologic-cancer) · [PTRC-HGSOC](#gynecologic-cancer) · [ISPY2](#breast-cancer) · [HER2 tumor ROIs](#breast-cancer) · [HCC-TACE-Seg](#abdominal--urologic-cancer) · [FHCC-PTRC-Melanoma](#head--neck-and-other-cancers)
- **Clinical notes and reports:** [MIMIC-IV-Note](#critical-cardiac--perioperative-care) · [MIMIC-CXR](#critical-cardiac--perioperative-care) · [MC-MED](#critical-cardiac--perioperative-care) · [HANCOCK](#head--neck-and-other-cancers)
- **ECG and waveforms:** [MUSIC](#critical-cardiac--perioperative-care) · [MIMIC-IV-ECG](#critical-cardiac--perioperative-care) · [EchoNext](#critical-cardiac--perioperative-care) · [MC-MED](#critical-cardiac--perioperative-care) · [VitalDB](#critical-cardiac--perioperative-care) · [Symile-MIMIC](#critical-cardiac--perioperative-care)
- **Echocardiography:** [MIMIC-IV-Echo](#critical-cardiac--perioperative-care) · [MUSIC](#critical-cardiac--perioperative-care) · [EchoNext](#critical-cardiac--perioperative-care) · [CheXchoNet](#critical-cardiac--perioperative-care)
- **Neurophysiology (EEG/MEG/iEEG):** [Cam-CAN](#brain--mental-health) · [Healthy Brain Network](#brain--mental-health) · [Human Connectome Project](#brain--mental-health) · [OpenNeuro](#repositories--platforms) · [PhysioNet](#repositories--platforms)

## Contributing

<details>
<summary>Checklist before opening a pull request</summary>

Suggestions are welcome. Check that the resource:

1. Is genuinely about multimodal medical AI, not general-purpose machine learning.
2. Has a working, canonical link that points to the resource itself rather than to an aggregator page.
3. Is not already listed. A collection inside a listed archive qualifies only if the same patients have at least two kinds of data.
4. For a dataset or platform, is added to [data/datasets.csv](data/datasets.csv), then run `python3 scripts/build_readme.py`. The README tables are generated, so do not edit them by hand.
5. For anything else, follows the table format of the section it joins.

Rows are ordered alphabetically, except papers, which run newest first within their subfield. See [AGENTS.md](AGENTS.md) for the column definitions and the full rules.

</details>

## License

[MIT](LICENSE)
