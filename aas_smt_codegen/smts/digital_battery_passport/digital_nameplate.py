from enum import Enum
from typing import Optional, List
from aas_smt_codegen.smts.contact_information import AddressInformation
from aas_smt_codegen.aas_types import Date, File, URI, MultiLanguageProperty
from aas_smt_codegen.annotate import element, invariant, NonEmptyList


@invariant(lambda self: self.marking_file.content_type.startswith("image/"))
class Marking:
    marking_name: str = element(
        id_short="MarkingName",
        description="""
            Context name of the symbols, labels and documentation of conformity based on DIN DKE SPEC 99100:

            * "Separate collection symbol" (6.2.2)

            * "Symbols for cadmium and lead" (6.2.3)

            * "Carbon footprint label" (6.2.4)

            * "Extinguishing agent" (6.2.5)""",
        semantic_id="0112/2///61987#ABA231#009",
        supplemental_semantic_ids=[
            "0173-1#02-ABI190#003",
            "urn:samm:io.admin-shell.idta.shared:3.1.0#markingName",
        ],
        display_name="marking name",
    )
    designation_of_certificate_or_approval: str = element(
        id_short="DesignationOfCertificateOrApproval",
        description="""Note: Approval identifier, reference to the certificate number, to
            be entered without spaces""",
        semantic_id="0112/2///61987#ABH783#003",
        supplemental_semantic_ids=[
            "0173-1#02-ABI975#002",
            "urn:samm:io.admin-shell.idta.shared:3.1.0#designationOfCertificateOrApproval",
        ],
        display_name="",
    )
    issue_date: Date = element(
        id_short="IssueDate",
        description="""'Note: format by lexical representation: CCYY-MM-DD Note: to be specified
            to the day '""",
        semantic_id="0112/2///61987#ABO097#001",
        supplemental_semantic_ids=[
            "0173-1#02-ABL774#001",
            "urn:samm:io.adurn:samm:io.admin-shell.idta.shared:3.1.0#issueDatemin-shell.idta.shared:3.1.0#issueDate",
        ],
        display_name="issue date",
    )
    expiry_date: Date = element(
        id_short="ExpiryDate",
        description="""Note: format by lexical representation: CCYY-MM-DD Note: to be specified
            to the day """,
        semantic_id="0112/2///61987#ABH830#002",
        supplemental_semantic_ids=[
            "0173-1#02-ABL775#001",
            "urn:samm:io.admin-shell.idta.shared:3.1.0#expiryDate",
        ],
        display_name="expiry date",
    )
    marking_file: File = element(
        id_short="MarkingFile",
        description="",
        semantic_id="0112/2///61987#ABO100#002",
        supplemental_semantic_ids=[
            "0173-1#02-ABI191#003",
            "urn:samm:io.admin-shell.idta.shared:3.1.0#markingFile",
        ],
        display_name="marking file",
    )
    marking_additional_text: Optional[str] = element(
        id_short="MarkingAdditionalText",
        description=""""Text should be used to provide the meaning of labels and symbols.\n\nDIN
            DKE Spec 99100 chapter reference: 6.2.5, 6.2.6 """,
        semantic_id="0112/2///61987#ABB146#007",
        supplemental_semantic_ids=[
            "0173-1#02-ABI192#003",
            "urn:samm:io.admin-shell.idta.shared:3.1.0#markingAdditionalText",
        ],
        display_name="marking additional text",
    )


class Status(Enum):
    Original = "original"
    Repurposed = "repurposed"
    Remanufactured = "remanufactured"
    Waste = "waste"


class BatteryNameplate:
    __id__ = "https://admin-shell.io/idta/SubmodelTemplate/DigitalBatteryPassport/DigitalNameplate/1/0"
    __id_short__ = "BatteryNameplate"
    __semantic_id__ = (
        "https://admin-shell.io/idta/digitalbatterypassport/nameplate/1/0/Nameplate"
    )
    __description__ = (
        "Contains the static nameplate attributes attached to the battery."
    )
    __supplemental_semantic_ids__ = [
        "urn:samm:io.admin-shell.idta.digital_nameplate:3.0.0",
        "urn:samm:io.admin-shell.idta.batterypass.digital_nameplate:1.0.0",
        "https://admin-shell.io/idta/nameplate/3/0/Nameplate",
    ]

    URI_of_the_product: URI = element(
        id_short="URIOfTheProduct",
        display_name="URI of the product",
        semantic_id="0112/2///61987#ABN590#002",
        description="The battery passport identifier is the unique identifier of a battery passport. \\n\\nDIN DKE Spec 99100 chapter reference: 6.1.2.1",
        supplemental_semantic_ids=[
            "0173-1#02-ABH173#003",
            "urn:samm:io.admin-shell.idta.digital_nameplate:3.0.0#uriOfTheProduct",
        ],
    )
    manufacturer_name: MultiLanguageProperty = element(
        id_short="ManufacturerName",
        display_name="manufacturer name",
        semantic_id="0112/2///61987#ABA565#009",
        description="Information identifying the manufacturer with a name.\n\nDIN DKE Spec 99100 chapter reference: 6.1.2.4",
        supplemental_semantic_ids=[
            "0173-1#02-AAO677#004",
            "urn:samm:io.admin-shell.idta.digital_nameplate:3.0.0#manufacturerName",
        ],
    )
    address_information: AddressInformation = element(
        id_short="AddressInformation",
        display_name="address information",
        semantic_id="https://admin-shell.io/zvei/nameplate/1/0/ContactInformations/AddressInformation",
        description="""The manufacturer information postal address, indicating a single contact point. Web address, if available; and web address, if available.
DIN DKE Spec 99100 chapter reference: 6.1.2.3
Note: This is drop-in of the ContactInformation Submodel""",
        supplemental_semantic_ids=[
            "https://admin-shell.io/smt-dropin/smt-dropin-use/1/0",
            "0112/2///61360_7#AAS002#001",
            "0173-1#02-AAQ837#008/0173-1#01-ADR448#008",
            "urn:samm:io.admin-shell.idta.digital_nameplate:3.0.0#addressInformation",
        ],
    )
    serial_number: str = element(
        id_short="SerialNumber",
        display_name="serial number",
        semantic_id="0112/2///61987#ABA951#009",
        description="""The battery identifier should be serialised, i.e., identifying each battery via a serial number.
DIN DKE Spec 99100 chapter reference: 6.1.2.2""",
        supplemental_semantic_ids=[
            "0173-1#02-AAM556#004",
            "urn:samm:io.admin-shell.idta.digital_nameplate:3.0.0#serialNumber",
        ],
    )
    date_of_manufacture: Date = element(
        id_short="DateOfManufacture",
        display_name="date of manufacture",
        semantic_id="0112/2///61987#ABB757#007",
        description="""The manufacturing date should not only relate to the battery model, but to the battery item.
The date code should comply with DINISO8601-1:2020-12 and ISO8601-2:2019.
DIN DKE Spec 99100 chapter reference: 6.1.3.2""",
        supplemental_semantic_ids=[
            "0173-1#02-AAR972#004",
            "urn:samm:io.admin-shell.idta.digital_nameplate:3.0.0#dateOfManufacture",
        ],
    )
    date_of_putting_into_service: Optional[Date] = element(
        id_short="DateOfPuttingIntoService",
        display_name="date of putting into service",
        semantic_id="urn:samm:io.admin-shell.idta.batterypass.digital_nameplate:1.0.0#dateOfPuttingIntoService",
        supplemental_semantic_ids=[],
    )
    unique_facility_identifier: str = element(
        id_short="UniqueFacilityIdentifier",
        display_name="unique facility identifier",
        semantic_id="https://admin-shell.io/idta/nameplate/3/0/UniqueFacilityIdentifier",
        description="""The manufacturing place should be uniquely identifiable.
DIN DKE Spec 99100 chapter reference: 6.1.3.1""",
        supplemental_semantic_ids=[
            "urn:samm:io.admin-shell.idta.digital_nameplate:3.0.0#uniqueFacilityIdentifier",
            "0173-1#02-AAV646#003",
        ],
    )
    life_cycle_stage: Status = element(
        id_short="LifeCycleStage",
        display_name="life cycle stage",
        semantic_id="0173-1#02-ABL841#001",
        description="""A battery passport must include information on the life cycle status of the battery.
The status of the battery must be defined as 'original' (0173-1#07-ACC020#001), 'repurposed'(0173-1#07-ACC021#001), 're-used'(0173-1#07-ACC022#001), 'remanufactured' (0173-1#07-ACC023#001) or 'waste' (0173-1#07-ACC024#001).
A new battery passport must be issued when a battery was subject to remanufacturing, repurpose or one of the treatment operations preparing for re-use and preparing for repurpose and is placed on the market again.
DIN DKE Spec 99100 chapter reference: 6.1.3.7""",
        supplemental_semantic_ids=[
            "urn:samm:io.admin-shell.idta.batterypass.digital_nameplate:1.0.0#batteryStatus"
        ],
    )
    operator_identifier: Optional[str] = element(
        id_short="OperatorIdentifier",
        display_name="operator identifier",
        semantic_id="urn:samm:io.admin-shell.idta.batterypass.digital_nameplate:1.0.0#operatorIdentifier",
        description="",
        supplemental_semantic_ids=[],
    )
    manufacturer_identifier: str = element(
        id_short="ManufacturerIdentifier",
        display_name="manufacturer identifier",
        semantic_id="urn:samm:io.admin-shell.idta.batterypass.technical_data:1.0.0#manufacturerIdentifier",
        supplemental_semantic_ids=[],
    )
    markings: NonEmptyList[Marking] = element(
        id_short="Markings__00__",
        display_name="markings",
        semantic_id="0112/2///61360_7#AAS006",
        description="""Should be used to provide all relevant marking information of the battery passport based on DIN DKE SPEC 99100 such as:
* Separate collection symbol (6.2.2)
* Symbols for cadmium and lead (6.2.3)
* Carbon footprint label (6.2.4)
* Extinguishing agent (6.2.5)
* Meaning of labels and symbols (6.2.6)
Note: CE marking is declared as mandatory according to EU Blue Guide""",
        supplemental_semantic_ids=[
            "0173-1#02-ABI563#003/0173-1#01-AHF849#003",
            "urn:samm:io.admin-shell.idta.digital_nameplate:3.0.0#markings",
        ],
        contains=element(
            id_short="",
            display_name="",
            description="",
            semantic_id="",
            supplemental_semantic_ids=[],
        ),
    )
    EU_declaration_of_conformity: List[str] = element(
        id_short="EUDeclarationOfConformity",
        display_name="EU declaration of conformity",
        semantic_id="urn:samm:io.admin-shell.idta.batterypass.digital_nameplate:1.0.0#euDeclarationOfConformity",
        description="""EU declaration of conformity
DIN DKE Spec 99100 chapter reference: 6.2.7""",
        supplemental_semantic_ids=[
            "0173-1#02-ABA889#003",
        ],
        contains=element(
            id_short="DocumentIdentifier",
            description="""Document identifier of the document (e.g., PDF) that can be found in the HandoverDocumentation Submodel.
DIN DKE Spec 99100 chapter reference: 6.2.7
""",
            display_name="document identifier",
            semantic_id="urn:samm:io.admin-shell.idta.handover_documentation:2.0.0#DocumentIdentifier",
            supplemental_semantic_ids=[],
        ),
    )
    results_of_test_reports_proving_compliance: NonEmptyList[str] = element(
        id_short="ResultsOfTestReportsProvingCompliance",
        display_name="",
        semantic_id="urn:samm:io.admin-shell.idta.batterypass.digital_nameplate:1.0.0#resultsOfTestReportsProvingCompliance",
        description="""Results of test reports proving compliance
DIN DKE Spec 99100 chapter reference: 6.2.8""",
        supplemental_semantic_ids=["0173-1#02-ABA705#003"],
        contains=element(
            id_short="DocumentIdentifier",
            description="""Document identifier of the document (e.g., PDF) that can be found in the HandoverDocumentation Submodel.
DIN DKE Spec 99100 chapter reference: 6.2.7
""",
            display_name="document identifier",
            semantic_id="urn:samm:io.admin-shell.idta.handover_documentation:2.0.0#DocumentIdentifier",
            supplemental_semantic_ids=[],
        ),
    )
