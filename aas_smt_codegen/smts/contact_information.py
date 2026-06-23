from aas_smt_codegen.annotate import element, invariant


class AddressInformation:
    name: str = element(
        id_short="",
        display_name="",
        description="",
        semantic_id="",
        supplemental_semantic_ids=[],
    )


class ContactInformation:
    __id__ = "..."
    __id_short__ = "ContactInformation"
    __semantic_id__ = "https://admin-shell.io/idta/digitalbatterypassport/contactinformation/1/0/ContactInformation"
    __description__ = "..."
    __supplemental_semantic_ids__ = []

    email_address: str = element(
        id_short="...",
        display_name="...",
        semantic_id="...",
        description="...",
        supplemental_semantic_ids=[],
    )
    telephone_number: str = element(
        id_short="...",
        display_name="...",
        semantic_id="...",
        description="...",
        supplemental_semantic_ids=[],
    )
