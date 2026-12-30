# Master Entity List

Every object modeled across the **90 assessed domains** — 612 object schemas, **503 distinct entity names**. Generated from each domain's `schemas/*.json` titles. Interactive: [entities.html](https://nyc.apievangelist.com/entities.html).

## Recurring entities (shared across domains)

Entities modeled in 2+ domains — the natural candidates for shared, citywide schemas.

| Entity | # domains | Domains |
|---|---|---|
| `BoardAppointment` | 2 | Brooklyn Borough President, Manhattan Borough President |
| `BookHold` | 2 | Brooklyn Public Library (BPL), Queens Public Library (QPL) |
| `Branch` | 3 | Brooklyn Public Library (BPL), New York Public Library (NYPL), Queens Public Library (QPL) |
| `Building` | 2 | NYC Buildings (DOB), NYC Housing (HPD) |
| `Candidate` | 2 | NYC Board of Elections, NYC Campaign Finance Board (CFB) |
| `CapitalProject` | 4 | NYC Parks & Recreation, NYC Design & Construction (DDC), NYC Mayor's Office of Operations (OPS), NYC School Construction Authority (SCA) |
| `Case` | 2 | NYC Veterans' Services (DVS), Queens District Attorney |
| `CaseStatistics` | 2 | Brooklyn District Attorney, NYC Medical Examiner (OCME) |
| `CatalogItem` | 3 | Brooklyn Public Library (BPL), New York Public Library (NYPL), Queens Public Library (QPL) |
| `Committee` | 2 | NYC Council, NYC Campaign Finance Board (CFB) |
| `CommunityBoard` | 4 | Brooklyn Borough President, NYC Community Boards, Manhattan Borough President, Queens Borough President |
| `CommunityBoardApplication` | 5 | Bronx Borough President, Brooklyn Borough President, Manhattan Borough President, Queens Borough President, Staten Island Borough President |
| `CommunityBoardAppointment` | 3 | Bronx Borough President, Queens Borough President, Staten Island Borough President |
| `CommunityResource` | 4 | Bronx District Attorney, Brooklyn District Attorney, Queens District Attorney, Staten Island District Attorney |
| `Complaint` | 5 | NYC Buildings (DOB), NYC Housing (HPD), NYC Business Integrity Commission (BIC), NYC Civilian Complaint Review (CCRB), NYC Correction (DOC) |
| `Contract` | 3 | NYC Comptroller, NYC Youth & Community Dev (DYCD), NYC Contract Services (MOCS) |
| `Development` | 2 | NYC Housing Authority (NYCHA), NYC Housing Development Corp (HDC) |
| `DigitalCollection` | 2 | Brooklyn Public Library (BPL), Queens Public Library (QPL) |
| `DigitalItem` | 2 | NYC Records (DORIS), New York Public Library (NYPL) |
| `DiscretionaryFundingAward` | 3 | Bronx Borough President, Queens Borough President, Staten Island Borough President |
| `Event` | 8 | NYC Parks & Recreation, Brooklyn Public Library (BPL), Bronx Borough President, Brooklyn Borough President, New York Public Library (NYPL), Queens Borough President, Queens Public Library (QPL), Staten Island Borough President |
| `Facility` | 3 | NYC Parks & Recreation, NYC Correction (DOC), NYC Health + Hospitals |
| `FundingAward` | 2 | Brooklyn Borough President, Manhattan Borough President |
| `Hearing` | 2 | NYC Standards & Appeals (BSA), NYC Admin Trials & Hearings (OATH) |
| `Inspection` | 5 | NYC Health (DOHMH), NYC Taxi & Limousine (TLC), NYC Consumer & Worker Protection (DCWP), NYC Fire (FDNY), NYC School Construction Authority (SCA) |
| `LandUseRecommendation` | 6 | Bronx Borough President, Brooklyn Borough President, NYC Community Boards, Manhattan Borough President, Queens Borough President, Staten Island Borough President |
| `Legislation` | 3 | NYC Council, Manhattan Borough President, NYC Public Advocate |
| `LibraryCard` | 2 | Brooklyn Public Library (BPL), Queens Public Library (QPL) |
| `LicenseApplication` | 2 | NYC Taxi & Limousine (TLC), NYC Consumer & Worker Protection (DCWP) |
| `PedestrianPlaza` | 2 | NYC Transportation (DOT), Citywide Event Coordination (CECM) |
| `PerformanceIndicator` | 2 | NYC Investigation (DOI), NYC Mayor's Office of Operations (OPS) |
| `Permit` | 2 | NYC Buildings (DOB), NYC Environmental Protection (DEP) |
| `PermitApplication` | 4 | NYC Parks & Recreation, NYC Buildings (DOB), Citywide Event Coordination (CECM), NYC Landmarks (LPC) |
| `PollSite` | 2 | NYC Board of Elections, Civic Engagement Commission (CEC) |
| `PressRelease` | 7 | Bronx Borough President, Bronx District Attorney, Brooklyn District Attorney, Manhattan District Attorney, Queens Borough President, Queens District Attorney, Staten Island District Attorney |
| `Program` | 9 | Bronx District Attorney, Brooklyn District Attorney, NYC Youth & Community Dev (DYCD), NYC End Domestic & Gender-Based Violence (ENDGBV), NYC Social Services (HRA), Manhattan District Attorney, NYC Criminal Justice (MOCJ), Queens District Attorney, Staten Island District Attorney |
| `Provider` | 3 | NYC Children's Services (ACS), NYC Youth & Community Dev (DYCD), NYC Health + Hospitals |
| `Publication` | 2 | NYC Independent Budget Office (IBO), NYC Law Department |
| `RecordsRequest` | 2 | NYC Records (DORIS), Payroll (OPA) |
| `Report` | 2 | Brooklyn Borough President, NYC Public Advocate |
| `Resolution` | 2 | NYC Standards & Appeals (BSA), Staten Island Borough President |
| `ServiceLocation` | 2 | NYC Community Safety (OCS), NYC Small Business Services (SBS) |
| `ServiceProvider` | 2 | NYC Aging (DFTA), NYC End Domestic & Gender-Based Violence (ENDGBV) |
| `ServiceReferral` | 2 | NYC Aging (DFTA), NYC Veterans' Services (DVS) |
| `ServiceRequest` | 2 | NYC311, NYC Technology & Innovation (OTI) |
| `Solicitation` | 5 | NYC Design & Construction (DDC), NYC Economic Development (EDC), NYC Criminal Justice (MOCJ), NYC Contract Services (MOCS), NYC School Construction Authority (SCA) |
| `TipSubmission` | 5 | Bronx District Attorney, Brooklyn District Attorney, Manhattan District Attorney, Queens District Attorney, Staten Island District Attorney |
| `Vehicle` | 2 | NYC Taxi & Limousine (TLC), NYC Business Integrity Commission (BIC) |
| `Vendor` | 2 | NYC Design & Construction (DDC), NYC Contract Services (MOCS) |
| `VendorPrequalification` | 2 | NYC Design & Construction (DDC), NYC School Construction Authority (SCA) |
| `VictimService` | 5 | Bronx District Attorney, Brooklyn District Attorney, Manhattan District Attorney, Queens District Attorney, Staten Island District Attorney |
| `Violation` | 3 | NYC Buildings (DOB), NYC Business Integrity Commission (BIC), NYC Fire (FDNY) |

## All entities by domain

- **NYC Parks & Recreation** (`nycgovparks.org`) — `CapitalProject`, `Event`, `Facility`, `Monument`, `Park`, `PermitApplication`, `Tree`
- **NYC Public Schools (DOE)** (`schools.nyc.gov`) — `CalendarEvent`, `EnrollmentApplication`, `School`, `SchoolDemographics`, `TestResult`
- **NYC Council** (`council.nyc.gov`) — `Committee`, `CouncilMember`, `DiscretionaryFunding`, `District`, `Legislation`, `Meeting`, `TestimonyRegistration`
- **NYC Board of Elections** (`vote.nyc`) — `BallotRequest`, `Candidate`, `Contest`, `Election`, `ElectionDistrict`, `ElectionResult`, `PollSite`
- **NYC311** (`nyc311`) — `Agency`, `ServiceDefinition`, `ServiceRequest`, `ServiceType`
- **NYC Buildings (DOB)** (`dob`) — `Building`, `CertificateOfOccupancy`, `Complaint`, `JobFiling`, `Permit`, `PermitApplication`, `Violation`
- **NYC Housing (HPD)** (`hpd`) — `AffordableHousingProject`, `Building`, `Complaint`, `HousingLotteryApplication`, `HousingMaintenanceViolation`, `LitigationCase`, `Registration`
- **NYC Transportation (DOT)** (`dot`) — `BikeRoute`, `Bridge`, `ParkingRegulation`, `PedestrianPlaza`, `SpeedHump`, `StreetWorkPermit`, `TrafficSignal`
- **NYC Health (DOHMH)** (`dohmh`) — `ChildcareCenter`, `EnvironmentalComplaint`, `FoodEstablishment`, `HealthFacility`, `Inspection`, `RodentInspection`, `VitalRecordRequest`
- **NYC Sanitation (DSNY)** (`dsny`) — `BulkPickupRequest`, `CollectionSchedule`, `DropOffSite`, `LitterBasket`, `SanitationDistrict`, `Tonnage`
- **NYPD** (`nypd`) — `Arrest`, `ComplaintReport`, `Officer`, `PoliceReportRequest`, `Precinct`, `ShootingIncident`
- **NYC Taxi & Limousine (TLC)** (`tlc`) — `Base`, `DriverLicense`, `Inspection`, `LicenseApplication`, `TaxiZone`, `TripDailyTotal`, `TripRecord`, `Vehicle`
- **NYC City Planning (DCP)** (`dcp`) — `CensusGeography`, `CommunityDistrict`, `LandUseApplication`, `NTA`, `TaxLot`, `ZoningDistrict`
- **NYC Comptroller** (`comptroller.nyc.gov`) — `Audit`, `ClaimAgainstCity`, `ClaimFiling`, `Contract`, `PensionHolding`, `SpendingTransaction`
- **NYC Housing Authority (NYCHA)** (`nycha`) — `CommunityFacility`, `Development`, `ResidentialAddress`, `ResidentStatistics`, `UtilityConsumption`, `WorkOrder`
- **NYC Children's Services (ACS)** (`acs`) — `ChildCareComplaint`, `ChildWelfareIndicator`, `FosterCareStatistics`, `JuvenileJusticeStatistics`, `PreventionService`, `Provider`
- **NYC Business Integrity Commission (BIC)** (`bic`) — `Complaint`, `Licensee`, `MarketBusiness`, `Registrant`, `TradeWasteLicenseApplication`, `Vehicle`, `Violation`
- **Brooklyn Public Library (BPL)** (`bklynlibrary`) — `BookHold`, `Branch`, `CatalogItem`, `DigitalCollection`, `ElectronicResource`, `Event`, `LibraryCard`
- **Bronx Borough President** (`bronxbp`) — `CommunityBoardApplication`, `CommunityBoardAppointment`, `DiscretionaryFundingAward`, `Event`, `LandUseRecommendation`, `PressRelease`
- **Bronx District Attorney** (`bronxda`) — `CaseStatistic`, `CommunityResource`, `PressRelease`, `Program`, `TipSubmission`, `VictimService`
- **Brooklyn Borough President** (`brooklynbp`) — `BoardAppointment`, `CommunityBoard`, `CommunityBoardApplication`, `Event`, `FundingAward`, `LandUseRecommendation`, `Report`
- **Brooklyn District Attorney** (`brooklynda`) — `CaseStatistics`, `CommunityResource`, `PressRelease`, `Program`, `TipSubmission`, `VictimService`
- **NYC Standards & Appeals (BSA)** (`bsa`) — `Application`, `Hearing`, `PreApplicationMeeting`, `Resolution`, `VarianceApplication`, `ZoningLot`
- **NYC Human Rights (CCHR)** (`cchr`) — `DiscriminationComplaint`, `InquiryStatistic`, `LegalGuidance`, `ProtectedClass`, `ResolutionStatistic`, `TrainingEvent`
- **NYC Civilian Complaint Review (CCRB)** (`ccrb`) — `Allegation`, `Complaint`, `MisconductComplaint`, `Penalty`, `PoliceOfficer`
- **Civic Engagement Commission (CEC)** (`cec`) — `CommissionMeeting`, `CommunityBoardTraining`, `CouncilPbBallotItem`, `LanguageAssistanceRequest`, `LepCommunityDistrict`, `LepLanguageEstimate`, `PbBallotResult`, `PbIdea`, `PbIdeaSubmission`, `PbProcess`, `PbProject`, `PbVotingSite`, `PollSite`, `PollSiteLanguageService`, `TrieNeighborhood`, `VlaLanguageAllotment`, `VoterTurnout`
- **Citywide Event Coordination (CECM)** (`cecm`) — `ApplicantResponse`, `CommunityNotice`, `EventConcern`, `EventType`, `PedestrianPlaza`, `PermitApplication`, `PermitArea`, `PermitEmbargo`, `PermitReview`, `PermittedEventOccurrence`, `StreetFairVendorComplaint`
- **NYC Campaign Finance Board (CFB)** (`cfb`) — `Candidate`, `Committee`, `Contribution`, `DisclosureFiling`, `Expenditure`, `PublicMatchingFundsPayment`
- **NYC City Clerk** (`cityclerk`) — `Ceremony`, `FundraisingReport`, `LobbyistFiling`, `LobbyistRegistration`, `MarriageLicense`, `MarriageLicenseApplication`
- **NYC Conflicts of Interest Board (COIB)** (`coib`) — `AdvisoryOpinion`, `AgencyDonation`, `EnforcementDisposition`, `FinancialDisclosureFiling`, `LegalDefenseTrustTransaction`, `Policymaker`
- **NYC Community Boards** (`communityboards`) — `BoardMeeting`, `BoardMembershipApplication`, `BudgetRequest`, `CommunityBoard`, `CommunityDistrictProfile`, `LandUseRecommendation`
- **City University of New York (CUNY)** (`cuny`) — `AdmissionsApplication`, `Campus`, `Course`, `DegreeProgram`, `EnrollmentStatistics`, `FacultyResearch`
- **Women's Issues / Gender Equity (CWI/CGE)** (`cwi`) — `CgeEvent`, `CgeReport`, `GenderEquityLaw`, `PayDataReport`, `PregnancyMortalityStat`, `ResourceOrganization`, `StreetHarassmentFinding`, `TaskForce`, `WomenOwnedBusiness`, `WorkforcePayBand`, `WorkshopRequest`
- **NYC Citywide Admin Services (DCAS)** (`dcas`) — `CityBuilding`, `CivilServiceTitle`, `EligibleListEntry`, `ExamRegistration`, `ExamSchedule`, `FleetVehicle`, `JobPosting`
- **NYC Cultural Affairs (DCLA)** (`dcla`) — `CapitalFunding`, `CulturalInstitution`, `CulturalOrganization`, `GrantApplication`, `MaterialsForTheArts`, `ProgramFunding`, `PublicArtwork`
- **NYC Consumer & Worker Protection (DCWP)** (`dcwp`) — `BusinessLicense`, `Charge`, `ConsumerComplaint`, `Inspection`, `LicenseApplication`, `WorkerProtectionCase`
- **NYC Design & Construction (DDC)** (`ddc`) — `AwardedContract`, `CapitalProject`, `Division`, `Solicitation`, `Vendor`, `VendorPrequalification`
- **NYC Environmental Protection (DEP)** (`dep`) — `GreenInfrastructure`, `Hydrant`, `Permit`, `ReservoirLevel`, `WaterConsumption`, `WaterQualitySample`, `WaterServiceRequest`
- **NYC Aging (DFTA)** (`dfta`) — `OlderAdultCenter`, `Participation`, `ProgramActivity`, `ServiceProvider`, `ServiceReferral`, `ServiceUnit`
- **NYC Homeless Services (DHS)** (`dhs`) — `DHSContact`, `DropInCenter`, `OutreachRequest`, `ShelterCensus`, `ShelterFacility`, `StreetHomelessCount`
- **NYC Correction (DOC)** (`doc`) — `Complaint`, `DailyPopulation`, `Facility`, `IncidentReport`, `PersonInCustody`, `Visit`
- **NYC Finance (DOF)** (`dof`) — `ACRISDocument`, `ParkingTicketPayment`, `ParkingViolation`, `PropertyExemption`, `PropertyTaxBill`, `PropertyValuation`
- **NYC Investigation (DOI)** (`doi`) — `CorruptionComplaint`, `Eviction`, `MarshalRevenue`, `PerformanceIndicator`, `PolicyRecommendation`, `PublicReport`
- **NYC Probation (DOP)** (`dop`) — `AnnualCaseSummary`, `CommunityProgram`, `NeonVolunteerOffer`, `ProbationOffice`, `RearrestRate`, `SupervisionMetric`
- **NYC Records (DORIS)** (`doris`) — `ArchivalCollection`, `DigitalItem`, `GovernmentPublication`, `HistoricalVitalRecord`, `HonoraryStreetName`, `RecordsRequest`
- **NYC Veterans' Services (DVS)** (`dvs`) — `AssistanceRequest`, `Case`, `ClientStatistics`, `ServiceReferral`, `VeteranOwnedBusiness`, `VeteranResource`
- **NYC Youth & Community Dev (DYCD)** (`dycd`) — `Contract`, `ParticipantDemographics`, `Program`, `ProgramApplication`, `ProgramSite`, `Provider`, `ServiceArea`
- **NYC Economic Development (EDC)** (`edc`) — `DevelopmentProject`, `FerryRidership`, `MappedCompany`, `PropertyAsset`, `RFPResponse`, `Solicitation`, `WiredBuilding`
- **NYC End Domestic & Gender-Based Violence (ENDGBV)** (`endgbv`) — `FamilyJusticeCenter`, `FundingGrantSummary`, `Indicator`, `ParticipantDemographicSummary`, `Program`, `ProviderListingSubmission`, `ServiceProvider`
- **NYC Fire (FDNY)** (`fdny`) — `CertificateOfFitness`, `Firehouse`, `FirePermitApplication`, `IncidentDispatch`, `Inspection`, `Violation`
- **NYC Housing Development Corp (HDC)** (`hdc`) — `BondIssue`, `Borrower`, `Development`, `FinancingApplication`, `FinancingProgram`
- **NYC Health + Hospitals** (`hhc`) — `Appointment`, `AppointmentRequest`, `Facility`, `FinancialAssistance`, `Pharmacy`, `Provider`, `Service`
- **NYC Social Services (HRA)** (`hra`) — `BenefitsApplication`, `BenefitsEligibility`, `CaseAction`, `CaseloadStatistic`, `Center`, `Program`
- **Housing Recovery (HRO / CDBG-DR)** (`hro`) — `ActionPlanComment`, `BackHomeIntake`, `BuildItBackMilestone`, `CdbgDrDocument`, `CdbgDrProgramAllocation`, `CdbgDrReimbursement`, `DamageReport`, `HroReport`, `IdaProgramBudget`, `SandyAgencyCost`, `SandyInundationArea`
- **NYC Independent Budget Office (IBO)** (`ibo`) — `DataRequest`, `FiscalDataTable`, `FiscalSeries`, `Publication`, `SchoolSpending`, `TaxDistribution`
- **NYC Law Department** (`law`) — `LawInternshipApplication`, `LegalCase`, `LegalDivision`, `MwbeStatistic`, `Publication`, `PublicServiceProgram`
- **NYC Landmarks (LPC)** (`lpc`) — `DesignatedBuilding`, `DesignationReport`, `HistoricDistrict`, `Landmark`, `LandmarkPermitApplication`, `PermitApplication`, `ViolationOrder`
- **Manhattan Borough President** (`manhattanbp`) — `BoardAppointment`, `CommunityBoard`, `CommunityBoardApplication`, `ConstituentCase`, `FundingAward`, `LandUseRecommendation`, `Legislation`
- **Manhattan District Attorney** (`manhattanda`) — `Office`, `PressRelease`, `Program`, `Prosecution`, `TipSubmission`, `VictimService`
- **NYC Climate & Environmental Justice (MOCEJ)** (`mocej`) — `BuildingBenchmark`, `ClimateProjection`, `ClimateResource`, `EJPlanComment`, `EmissionsInventoryEntry`, `FloodVulnerability`
- **NYC Criminal Justice (MOCJ)** (`mocj`) — `DataReport`, `JailPopulationMetric`, `Program`, `ProgramReferral`, `Solicitation`, `SupervisedReleaseDocket`
- **NYC Contract Services (MOCS)** (`mocs`) — `CityRecordNotice`, `Contract`, `DiscretionaryAward`, `DoingBusinessEntity`, `ProposalSubmission`, `Solicitation`, `Vendor`
- **Ethnic & Community Media (MOECM)** (`moecm`) — `AdPlacement`, `AdPlacementReport`, `AdSpendWaiver`, `AgencyAdSpendSummary`, `AgencyEcmCompliance`, `DirectoryApplication`, `DirectoryOutlet`, `LatinMediaOrganization`
- **NYC Environmental Remediation (OER)** (`moer`) — `CleanupProject`, `EDesignation`, `EnvironmentalSite`, `NoticeToProceed`, `NoticeToProceedRequest`, `RemediationStatus`
- **Food Policy (MOFP)** (`mofp`) — `EmergencyFoodServiceCount`, `FarmersMarket`, `FoodHelpSite`, `FoodMetric`, `FoodPurchase`, `FoodStandardsAgencyCompliance`, `FoodStandardsComplianceReport`, `GoodFoodPurchasingReport`, `PlantPoweredSignatory`, `SnapCaseload`, `SnapCenter`, `SupplyGapNeighborhood`, `VendorSpend`
- **Immigrant Affairs (MOIA)** (`moia`) — `EnglishClass`, `ImmigrantServingOrganization`, `InterpretationRequest`, `InterpreterWaitTime`, `KnowYourRightsEngagement`, `LanguageAccessAgencyReport`, `LanguageAccessCoordinator`, `LegalScreeningRequest`, `LegalSupportCenter`, `MoiaProgram`, `OutreachEventRequest`
- **NYC Media & Entertainment (MOME)** (`mome`) — `FilmPermit`, `FilmPermitApplication`, `MarchInspection`, `MediaProgram`, `ProductionCompany`, `ScreenActivity`
- **NYC Emergency Management (NYCEM)** (`nycem`) — `EmergencyIncident`, `EmergencyNotification`, `EvacuationCenter`, `HurricaneEvacuationZone`, `MitigationAction`, `NotifyNYCSubscription`, `PreparednessResource`
- **NYC Opportunity (Economic Opportunity)** (`nycopportunity`) — `BenefitsProgram`, `EquityIndicator`, `PovertyMeasureRecord`, `ScreeningReferral`, `ScreeningRequest`, `ScreeningResult`, `SocialServiceSite`, `WorkforceMetric`
- **NYC Service** (`nycservice`) — `PartnerOrganization`, `ServiceReport`, `Volunteer`, `VolunteerCount`, `VolunteerismSurveyResult`, `VolunteerOpportunity`, `VolunteerSignup`
- **New York Public Library (NYPL)** (`nypl`) — `Branch`, `CatalogItem`, `Collection`, `DigitalItem`, `Event`, `Hold`
- **NYC Admin Trials & Hearings (OATH)** (`oath`) — `Decision`, `Hearing`, `Summons`, `SummonsDispute`, `TrialCase`
- **NYC Medical Examiner (OCME)** (`ocme`) — `CaseStatistics`, `DeathRecordRequest`, `FamilyServicesCenter`, `ForensicService`, `MissingPerson`, `MonthlyIndicator`
- **NYC Community Safety (OCS)** (`ocs`) — `CommunityGrant`, `CommunityPartner`, `CrisisResponse`, `SafetyIndicator`, `ServiceLocation`, `SupportRequest`
- **Labor Relations (OLR)** (`olr`) — `CollectiveBargainingAgreement`, `DcpFee`, `DcpPlanFinance`, `FsaEnrollment`, `HealthBenefitsChange`, `HealthPlan`, `MayoralPersonnelOrder`, `RepresentedTitle`
- **NYC Management & Budget (OMB)** (`omb`) — `BudgetPublication`, `CapitalBudgetLine`, `CommunityBoardBudgetRequest`, `ExpenseBudgetLine`, `FinancialPlanLine`, `RevenueBudgetLine`
- **Payroll (OPA)** (`opa`) — `AgencyPayrollSummary`, `AutoFringeBenefit`, `DirectDepositEnrollment`, `OpaForm`, `PayCalendar`, `PayrollRecord`, `RecordsRequest`, `TitlePaySummary`, `TrainingClass`, `W2DuplicateRequest`
- **NYC Mayor's Office of Operations (OPS)** (`ops`) — `AgencyResource`, `AgencyServiceGoal`, `CapitalProject`, `CustomerServiceFeedback`, `FacilityInspection`, `PerformanceIndicator`
- **Special Enforcement (OSE)** (`ose`) — `ClassBMultipleDwelling`, `IllegalRentalComplaint`, `ListingVerification`, `ProhibitedBuilding`, `RegisteredListing`, `ShortTermRentalRegistration`, `ShortTermRentalRegistrationApplication`
- **NYC Technology & Innovation (OTI)** (`oti`) — `APIGatewayService`, `BroadbandAsset`, `LinkNYCKiosk`, `OpenDataset`, `ServiceRequest`, `WiFiHotspot`
- **NYC Public Design Commission (PDC)** (`pdc`) — `CollectionItem`, `Commissioner`, `DesignAward`, `DesignProject`, `DesignSubmission`, `ReviewMeeting`
- **NYC Public Advocate** (`pubadvocate`) — `Legislation`, `OmbudsmanComplaint`, `PublicInterestRequest`, `Report`, `WatchlistBuilding`, `WorstLandlord`
- **Queens Borough President** (`queensbp`) — `CommunityBoard`, `CommunityBoardApplication`, `CommunityBoardAppointment`, `DiscretionaryFundingAward`, `Event`, `LandUseRecommendation`, `PressRelease`
- **Queens District Attorney** (`queensda`) — `Case`, `ColdCase`, `CommunityResource`, `PressRelease`, `Program`, `TipSubmission`, `VictimService`
- **Queens Public Library (QPL)** (`queenslibrary`) — `BookHold`, `Branch`, `CatalogItem`, `DigitalCollection`, `Event`, `LibraryCard`
- **NYC Small Business Services (SBS)** (`sbs`) — `BusinessImprovementDistrict`, `BusinessIncentive`, `CertifiedBusiness`, `JobListing`, `MWBECertificationApplication`, `ServiceLocation`, `WorkforceEvent`
- **NYC School Construction Authority (SCA)** (`sca`) — `CapitalProject`, `EnrollmentCapacity`, `Inspection`, `PrequalifiedFirm`, `Solicitation`, `UpcomingContract`, `VendorPrequalification`
- **Staten Island Borough President** (`statenislandbp`) — `CommunityBoardApplication`, `CommunityBoardAppointment`, `ConstituentRequest`, `DiscretionaryFundingAward`, `Event`, `LandUseRecommendation`, `Resolution`
- **Staten Island District Attorney** (`statenislandda`) — `CommunityResource`, `PressRelease`, `Program`, `ProsecutionStatistics`, `TipSubmission`, `VictimService`
- **NYC Tax Commission** (`taxcommission`) — `Article7Petition`, `AssessmentAction`, `AssessmentAppeal`, `Determination`, `Property`, `Representative`
