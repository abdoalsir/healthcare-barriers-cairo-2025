* Barriers to healthcare access among displaced Sudanese adults in Cairo.
* Analyst: Abdulrahman Sirelkhatim.
* Recoding and skip logic are applied by 2_cleaning/cleaning.py.

* NOTE: Update the FILE path below before running.
GET DATA
  /TYPE=XLSX
  /FILE="1_data/cleaned/cleaned_data.xlsx"
  /SHEET=NAME "Sheet1"
  /CELLRANGE=FULL
  /READNAMES=ON
  /ASSUMEDSTRWIDTH=100.
EXECUTE.
DATASET NAME barriers WINDOW=FRONT.

VALUE LABELS
  Gender_num 1 "Male" 2 "Female"
  /Education_num 1 "No formal" 2 "Primary" 3 "Secondary" 4 "University"
    5 "Post-graduate"
  /Education_3cat 1 "Below secondary" 2 "Secondary" 3 "Higher"
  /MaritalStatus_num 1 "Single" 2 "Married" 3 "Divorced/Widowed"
  /Occupation_num 1 "Unemployed" 2 "Employed" 3 "Freelance"
  /ResidenceDuration_num 1 "3-6 months" 2 "7-12 months" 3 "1-2 years" 4 "Over 2 years"
  /DisplacementReason_num 1 "Economic" 2 "Political" 3 "Conflict"
  /HasDocumentation_num 1 "None" 2 "Partial" 3 "Complete"
  /HasCompleteDoc 0 "No or partial" 1 "Complete"
  /IncomeSource_num 1 "NGOs/UNHCR" 2 "Family support" 3 "Employment"
  /Satisfaction_num 1 "Very dissatisfied" 2 "Dissatisfied" 3 "Neutral"
    4 "Satisfied" 5 "Very satisfied"
  /MedicationDifficulty_num 1 "Never" 2 "Rarely" 3 "Often" 4 "Always"
  /HealthInfoSource_num 1 "Friends/Family" 2 "Organizations" 3 "Internet"
    4 "Healthcare workers"
  /BarrierLevel 1 "Low (0-2)" 2 "Medium (3-5)" 3 "High (6-8)".
VALUE LABELS IsCaregiver_num HasNearbyFacility_num Visited6Months_num
  HasChronicIllness_num ConditionWorsened_num MentalHealthAffected_num
  ReceivedMedication_num KnowsFreeCare_num ProvidersUnderstand_num
  Fac_Government Fac_Private Fac_NGO Srv_PrimaryCare Srv_Emergency
  Srv_Specialist Srv_MentalHealth Srv_Medication Bar_Cost Bar_Documentation
  Bar_Language Bar_Distance Bar_Waiting Bar_Discrimination Bar_Knowledge
  Imp_Financial Imp_Affordable Imp_Bureaucracy Imp_Awareness Imp_Treatment
  0 "No" 1 "Yes".

* Tables 1 to 9: descriptives.
DESCRIPTIVES VARIABLES=Age TotalBarriers
  /STATISTICS=MEAN STDDEV MIN MAX.
FREQUENCIES VARIABLES=Gender_num Education_num MaritalStatus_num Occupation_num
  ResidenceDuration_num DisplacementReason_num HasDocumentation_num
  IncomeSource_num.
FREQUENCIES VARIABLES=IsCaregiver_num HasNearbyFacility_num Visited6Months_num
  HasChronicIllness_num ConditionWorsened_num MentalHealthAffected_num
  ReceivedMedication_num KnowsFreeCare_num ProvidersUnderstand_num
  Satisfaction_num MedicationDifficulty_num MedicationReason
  HealthInfoSource_num BarrierLevel.
FREQUENCIES VARIABLES=Fac_Government Fac_Private Fac_NGO Srv_PrimaryCare
  Srv_Emergency Srv_Specialist Srv_MentalHealth Srv_Medication.
FREQUENCIES VARIABLES=Bar_Cost Bar_Documentation Bar_Language Bar_Distance
  Bar_Waiting Bar_Discrimination Bar_Knowledge.
FREQUENCIES VARIABLES=Imp_Financial Imp_Affordable Imp_Bureaucracy Imp_Awareness
  Imp_Treatment.

* Table 10: chi-square associations.
CROSSTABS
  /TABLES=Bar_Cost BY Gender_num
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=Bar_Cost BY Education_num
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=Bar_Knowledge BY Education_num
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=Bar_Documentation BY HasDocumentation_num
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=ReceivedMedication_num BY HasChronicIllness_num
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=ReceivedMedication_num BY HasDocumentation_num
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=Visited6Months_num BY HasDocumentation_num
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=Visited6Months_num BY HasNearbyFacility_num
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=MentalHealthAffected_num BY BarrierLevel
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=ConditionWorsened_num BY Visited6Months_num
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.

* Section 4.9.1: the income source p-value (0.715) is from medication difficulty.
CROSSTABS
  /TABLES=ReceivedMedication_num BY IncomeSource_num
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.
CROSSTABS
  /TABLES=MedicationDifficulty_num BY IncomeSource_num
  /STATISTICS=CHISQ
  /CELLS=COUNT ROW EXPECTED.

* Table 11: t-tests.
T-TEST GROUPS=Gender_num(1 2)
  /VARIABLES=TotalBarriers.
T-TEST GROUPS=HasCompleteDoc(0 1)
  /VARIABLES=TotalBarriers.
T-TEST GROUPS=Visited6Months_num(0 1)
  /VARIABLES=TotalBarriers.
T-TEST GROUPS=IsCaregiver_num(0 1)
  /VARIABLES=TotalBarriers.

* Table 12 and section 4.11: correlations.
CORRELATIONS
  /VARIABLES=TotalBarriers ConditionWorsened_num MentalHealthAffected_num
    ReceivedMedication_num Visited6Months_num
  /PRINT=TWOTAIL NOSIG.
CORRELATIONS
  /VARIABLES=Bar_Cost Bar_Documentation Bar_Language Bar_Distance
    Bar_Waiting Bar_Discrimination Bar_Knowledge
  /PRINT=TWOTAIL NOSIG.

* Table 13: logistic regression models.
LOGISTIC REGRESSION VARIABLES Visited6Months_num
  /METHOD=ENTER Age Gender_num Education_3cat HasCompleteDoc
    HasNearbyFacility_num
  /CONTRAST (Gender_num)=Indicator(1)
  /CONTRAST (Education_3cat)=Indicator(1)
  /CONTRAST (HasCompleteDoc)=Indicator(1)
  /CONTRAST (HasNearbyFacility_num)=Indicator(1)
  /PRINT=GOODFIT CI(95)
  /CRITERIA=PIN(0.05) POUT(0.10) ITERATE(20) CUT(0.5).
LOGISTIC REGRESSION VARIABLES MentalHealthAffected_num
  /METHOD=ENTER TotalBarriers Gender_num Age
    HasChronicIllness_num Visited6Months_num
  /CONTRAST (Gender_num)=Indicator(1)
  /CONTRAST (HasChronicIllness_num)=Indicator(1)
  /CONTRAST (Visited6Months_num)=Indicator(1)
  /PRINT=GOODFIT CI(95)
  /CRITERIA=PIN(0.05) POUT(0.10) ITERATE(20) CUT(0.5).
LOGISTIC REGRESSION VARIABLES ReceivedMedication_num
  /METHOD=ENTER HasChronicIllness_num HasCompleteDoc Bar_Cost
    Bar_Knowledge IncomeSource_num
  /CONTRAST (HasChronicIllness_num)=Indicator(1)
  /CONTRAST (HasCompleteDoc)=Indicator(1)
  /CONTRAST (IncomeSource_num)=Indicator(1)
  /PRINT=GOODFIT CI(95)
  /CRITERIA=PIN(0.05) POUT(0.10) ITERATE(20) CUT(0.5).
LOGISTIC REGRESSION VARIABLES KnowsFreeCare_num
  /METHOD=ENTER Age Education_3cat ResidenceDuration_num
    HealthInfoSource_num
  /CONTRAST (Education_3cat)=Indicator(1)
  /CONTRAST (ResidenceDuration_num)=Indicator(1)
  /CONTRAST (HealthInfoSource_num)=Indicator(4)
  /PRINT=GOODFIT CI(95)
  /CRITERIA=PIN(0.05) POUT(0.10) ITERATE(20) CUT(0.5).

* NOTE: Update the SAVE OUTFILE path below before running.
SAVE OUTFILE="1_data/cleaned/cleaned_data.sav".
