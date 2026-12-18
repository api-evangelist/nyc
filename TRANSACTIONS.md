# Citizen-Transaction Taxonomy

The **78 net-new write workflows** — one per domain — grouped into reusable primitives. The city needs a handful of transaction patterns, built once and reused. Interactive: [transactions.html](https://nyc.apievangelist.com/transactions.html).

## Apply (34)

- **City University of New York (CUNY)** — `AdmissionsApplication (submit a CUNY application)`
- **NYC Cultural Affairs (DCLA)** — `Apply for a Cultural Development Fund grant (GrantApplication) — the core transaction with no API, locked in the Salesforce Grants Management System`
- **NYC Tax Commission** — `AssessmentAppeal — file a property-tax assessment appeal (Application for Correction).`
- **NYC Social Services (HRA)** — `BenefitsApplication — apply for and track SNAP / Cash Assistance / Medicaid, today locked in the ACCESS HRA portal`
- **NYC Community Boards** — `BoardMembershipApplication — a resident applies to serve on their community board. Today five separate Borough President intakes (Brooklyn: JotForm + PDF); no API, no status.`
- **Queens Public Library (QPL)** — `BookHold — place a hold/reservation on a catalog item (also: library-card application)`
- **Brooklyn Borough President** — `CommunityBoardApplication — apply to serve on a Brooklyn community board (net-new write; today only a web form).`
- **Manhattan Borough President** — `CommunityBoardApplication — apply to serve on a Manhattan community board (today a Forminator web form / PDF, no API)`
- **Queens Borough President** — `CommunityBoardApplication — apply to serve on a Queens community board (today an HTML/PDF form)`
- **Staten Island Borough President** — `CommunityBoardApplication — apply to serve on a Staten Island community board (today an opaque Weebly form)`
- **Bronx Borough President** — `CommunityBoardApplication — apply to serve on one of the Bronx's twelve community boards (today a PDF/email; no structured intake or status).`
- **NYC Campaign Finance Board (CFB)** — `DisclosureFiling — a filer submits a disclosure statement (today only via the login-walled C-SMART disclosure application)`
- **NYC Public Schools (DOE)** — `EnrollmentApplication`
- **NYC Citywide Admin Services (DCAS)** — `ExamRegistration — register for a civil-service exam (alt: JobApplication)`
- **NYC Consumer & Worker Protection (DCWP)** — `File a consumer complaint (ConsumerComplaint) and apply for a business license (LicenseApplication) — the two citizen writes with no API`
- **NYC Media & Entertainment (MOME)** — `FilmPermitApplication — apply for a film/photography permit via API instead of the login-walled E-Apply portal`
- **NYC Housing Development Corp (HDC)** — `FinancingApplication — a developer submits a Developer Intake Form requesting HDC bond + subsidy financing under a program (New Construction/ELLA/Mix and Match/Preservation/PACT) for a development. A B2G/developer write; HDC is financier-facing, so there is no citizen write in this domain, and submission does not indicate acceptance.`
- **NYC Fire (FDNY)** — `FirePermitApplication — apply for and track a fire permit / Certificate of Operation / inspection request via FDNY Business`
- **NYC Housing (HPD)** — `HousingLotteryApplication`
- **NYC Landmarks (LPC)** — `LandmarkPermitApplication — file a Certificate of Appropriateness / No Effect / Minor Work application (today Salesforce Portico only, no API)`
- **NYC Law Department** — `LawInternshipApplication — submit a legal internship / fellowship application (the one citizen-initiated transaction with this agency)`
- **NYC Taxi & Limousine (TLC)** — `LicenseApplication`
- **NYC Small Business Services (SBS)** — `MWBECertificationApplication — apply for M/WBE (also EBE/LBE) certification; no API today, only the MyCity Business portal.`
- **NYC City Clerk** — `MarriageLicenseApplication — a couple applies for a NYC marriage license (today only via Project Cupid's Unqork screens)`
- **NYC Parks & Recreation** — `PermitApplication`
- **NYC Buildings (DOB)** — `PermitApplication`
- **NYC Youth & Community Dev (DYCD)** — `ProgramApplication — apply to a program (e.g. an SYEP application)`
- **NYC Contract Services (MOCS)** — `ProposalSubmission — an enrolled (Filed) PASSPort vendor submits a bid or proposal to a released solicitation. B2G; today UI-only inside the Ivalua-based PASSPort application.`
- **NYC Opportunity (Economic Opportunity)** — `ScreeningReferral — a resident (or caseworker/CBO with consent) saves a benefits screen and hands it off to apply, carrying the matched program codes into the administering agency's application (HRA createApplication for SNAP/Cash Assistance/Medicaid). Today the Screening API is stateless and ACCESS NYC's share is a WordPress email/SMS. A citizen write.`
- **NYC Aging (DFTA)** — `ServiceReferral — connect an older adult to DFTA services (case management, meals, benefits, caregiver, elder abuse, center enrollment) with an urgent path to Aging Connect / Adult Protective Services.`
- **NYC Business Integrity Commission (BIC)** — `TradeWasteLicenseApplication — apply for a trade waste license/registration`
- **NYC Standards & Appeals (BSA)** — `VarianceApplication — file a zoning variance / special permit / extension / appeal (today a paper PDF-form process)`
- **NYC Design & Construction (DDC)** — `VendorPrequalification — a firm submits a prequalification / expression of interest (optionally against a solicitation, with an optional City Record notice opt-in). A B2G write; DDC is vendor-facing, so there is no citizen write in this domain.`
- **NYC School Construction Authority (SCA)** — `VendorPrequalification — apply to become a prequalified SCA vendor`

## Pay (1)

- **NYC Finance (DOF)** — `ParkingTicketPayment — pay a parking/camera violation via API instead of the CityPay-only web form.`

## Report / Complain (18)

- **NYC Human Rights (CCHR)** — `A typed DiscriminationComplaint intake API (report discrimination) — replacing the untyped Report Discrimination HTML form.`
- **NYC Children's Services (ACS)** — `ChildCareComplaint — submit a complaint about a child care provider (models the provider concern, never case data; abuse routed to the State Central Register)`
- **NYC Investigation (DOI)** — `CorruptionComplaint — file and track a fraud/waste/corruption tip (with anonymous filing and Whistleblower-Law protection), the transaction that starts every DOI investigation and today lives only in a vendor Kaseware form.`
- **NYC Medical Examiner (OCME)** — `DeathRecordRequest — request and track a decedent's medical-examiner casefile record/report`
- **NYC Climate & Environmental Justice (MOCEJ)** — `EJPlanComment — a New Yorker submits a comment on EJNYC All In, the City's draft Environmental Justice Plan, during its 2027-01-04 to 2027-03-19 public review. Today: in-person hearings and Google Forms. (LL97 emissions-report filing was checked: it is DOB's, on nyc.beam-portal.org.)`
- **NYC Conflicts of Interest Board (COIB)** — `FinancialDisclosureFiling — a public servant files/attests an annual financial disclosure report, today locked inside the login-only COIB filing website with no API`
- **NYC Civilian Complaint Review (CCRB)** — `MisconductComplaint — file a police-misconduct complaint against an officer via API (today an online web form only)`
- **NYC Public Advocate** — `OmbudsmanComplaint — file and track a 'help with a city agency' case against a NYC agency`
- **NYC Homeless Services (DHS)** — `OutreachRequest — request street outreach for a person experiencing homelessness (today only via NYC311)`
- **NYPD** — `PoliceReportRequest`
- **NYC311** — `ServiceRequest (Open311)`
- **Bronx District Attorney** — `TipSubmission — a structured, trackable intake for a crime tip, a Civilian Complaint Unit complaint of police misconduct, or a FOIL records request (today a phone call to 718-590-2300 or an email to FOILREQUEST@BRONXDA.NYC.GOV, with no tracking number).`
- **Staten Island District Attorney** — `TipSubmission — an API for the confidential drug/scam tip forms (today Contact Form 7 email only)`
- **Manhattan District Attorney** — `TipSubmission — submit a routable tip to a DA bureau (no API today; only a generic reCAPTCHA contact form). FOIL is delegated off-site to NYC OpenRecords.`
- **Queens District Attorney** — `TipSubmission — submit a tip, cold-case lead, or FOIL request (no inbound channel today)`
- **Brooklyn District Attorney** — `TipSubmission — submit and track a confidential tip (report fraud, an unsafe landlord, a hate incident, trafficking, or information on an open case)`
- **NYC Correction (DOC)** — `VisitScheduling — schedule a visit with a person in custody (no API today; arranged by phone, in person, or vendor portal). Complaint / records request is a second net-new write.`
- **NYC Environmental Protection (DEP)** — `WaterServiceRequest`

## Register / Subscribe (3)

- **NYC Mayor's Office of Operations (OPS)** — `CustomerServiceFeedback — a resident or business owner leaves structured feedback about an agency interaction or walk-in center, keyed to the MMR agency code and CORE facility. Today an ASP.NET event-registration form with no open twin.`
- **NYC Emergency Management (NYCEM)** — `NotifyNYCSubscription — subscribe to Notify NYC emergency alerts by channel, location, and category through an owned write API`
- **NYC Council** — `TestimonyRegistration`

## Schedule / Reserve (4)

- **NYC Health + Hospitals** — `AppointmentRequest — request/book an appointment (no write in the live FHIR surface)`
- **NYC Sanitation (DSNY)** — `BulkPickupRequest`
- **New York Public Library (NYPL)** — `Hold (BookHold) — place and track a reservation on a catalog item via a clean, agent-native public API (backed by NYPL's existing internal hold services)`
- **Brooklyn Public Library (BPL)** — `place a hold (BookHold)`

## Request records / service (5)

- **NYC Independent Budget Office (IBO)** — `DataRequest — an API for the 'Ask IBO' data/analysis request, today a web form / email only`
- **NYC Criminal Justice (MOCJ)** — `ProgramReferral — route a person or court case to a MOCJ-coordinated program`
- **NYC Records (DORIS)** — `RecordsRequest — request/retrieve a record: order a copy of a historical vital record, an archival item/photo, a library publication, or file a FOIL request`
- **NYC Veterans' Services (DVS)** — `ServiceReferral — make a VetConnectNYC care-coordination referral connecting a veteran to services (housing, benefits, VA claims, health, employment, education, food, legal), routed to DVS Care Coordinators with an urgent path to a Veteran Resource Center.`
- **NYC Health (DOHMH)** — `VitalRecordRequest`

## Dispute / Appeal / File (2)

- **NYC Comptroller** — `ClaimFiling`
- **NYC Admin Trials & Hearings (OATH)** — `SummonsDispute — respond to / dispute a summons (request a hearing) via an owned API`

## Other (11)

- **NYC Board of Elections** — `BallotRequest`
- **NYC Management & Budget (OMB)** — `CommunityBoardBudgetRequest — a community board submits a capital or expense budget request that is routed to the responsible agency and answered; today OMB publishes only the resulting register (vn4m-mk4t), with no API to submit, track or respond.`
- **NYC Public Design Commission (PDC)** — `DesignSubmission — a City agency (via its PDC liaison) submits a project for design review (category, requested level of review, lead + secondary agencies, Community Board / Council District, interagency approvals, and attachments). A B2G write; PDC is agency-facing, so there is no citizen write in this domain.`
- **NYC Probation (DOP)** — `NeonVolunteerOffer — a New Yorker offers to volunteer at, or donate to, a NeON Nutrition Kitchen or Clothing Closet. The Volunteer/Donate page exists with no intake mechanism at all. A genuine citizen write that touches no probation-client data.`
- **NYC Environmental Remediation (OER)** — `NoticeToProceedRequest — an owner/developer requests a Notice to Proceed (or enrolls a brownfield site in the Voluntary Cleanup Program) to proceed on a contaminated or (E)/CEQR-designated parcel. A B2G write, today a manual EPIC-portal-and-email intake; OER serves owners/developers, so there is no general citizen write in this domain.`
- **NYC Technology & Innovation (OTI)** — `One owned, unified gateway + catalog API — plus two write surfaces: register a dataset, and request an api.nyc.gov gateway key.`
- **NYC End Domestic & Gender-Based Violence (ENDGBV)** — `ProviderListingSubmission — a service-provider organization adds, updates or removes its own NYC HOPE directory listing (today a Survey123 form). Survivor-safe by construction: organization-level data only, the verification contact is write-only and never published, and no survivor-facing write exists in this design.`
- **NYC Economic Development (EDC)** — `RFPResponse — register interest in / submit a proposal to an EDC solicitation (RFP/RFEI)`
- **NYC Transportation (DOT)** — `StreetWorkPermit`
- **NYC Community Safety (OCS)** — `SupportRequest — a New Yorker (or trusted referrer) requests non-police, non-emergency community-safety support — violence interruption, survivor services, hate/bias incident support or mental-health follow-up — routed to the right OCS office and partner. Today there is no intake; the OCS contact form only takes media, partnership and general questions.`
- **NYC Housing Authority (NYCHA)** — `WorkOrder`

