"""
Data models for the apartment management system.
"""

import json
from typing import Dict, List

from pydantic import BaseModel


class Parameters(BaseModel):
    """
    Configuration parameters for the apartment management system.

    Attributes:
    ----------
        apartments_json_path: File with apartments.
        tenants_json_path: File with tenants.
        transfers_json_path: File with transfers.
        bills_json_path: File with bills.
        tenants_blacklist_json_path: File with tenants blacklist.
        apartment_events_json_path: File with apartment events.
        max_transfer_pln: Largest allowed transfer.
        max_refund_pln: Largest allowed refund.
    """

    apartments_json_path: str = "data/apartments.json"
    tenants_json_path: str = "data/tenants.json"
    transfers_json_path: str = "data/transfers.json"
    bills_json_path: str = "data/bills.json"
    tenants_blacklist_json_path: str = "data/tenants_blacklist.json"
    apartment_events_json_path: str = "data/apartment_events.json"

    max_transfer_pln: float = 4500.0
    max_refund_pln: float = 2500.0


class Room(BaseModel):
    """
    A room model in the apartment.

    Attributes:
    ----------
        name: Room name.
        area_m2: Area in square metres.
    """

    name: str
    area_m2: float


class Apartment(BaseModel):
    """
    An apartment model containing details about the apartment and its rooms.

    Attributes:
    ----------
        key: Unique identifier.
        name: Display name.
        location: Address.
        area_m2: Total area in square metres.
        rooms: Rooms indexed by room key.
    """

    key: str
    name: str
    location: str
    area_m2: float
    rooms: Dict[str, Room]

    @staticmethod
    def from_json_file(file_path: str) -> Dict[str, "Apartment"]:
        """
        Load apartments from a JSON file and return a dictionary of Apartment instances.

        Args:
        ----
            file_path (str): Path to the JSON file with apartments.

        Returns:
        -------
            Dict[str, Apartment]: Loaded apartments.
        """
        data = None
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        assert isinstance(data, dict), "Expected a dictionary of apartments"
        return {key: Apartment(**apartment) for key, apartment in data.items()}


class Tenant(BaseModel):
    """
    A tenant model in the apartment management system.

    Attributes:
    ----------
        name: Full name.
        apartment: Key of the rented apartment.
        room: Key of the rented room.
        rent_pln: Monthly rent.
        deposit_pln: Required deposit.
        date_agreement_from: Agreement start, YYYY-MM-DD.
        date_agreement_to: Agreement end, YYYY-MM-DD.
    """

    name: str
    apartment: str
    room: str
    rent_pln: float
    deposit_pln: float
    date_agreement_from: str
    date_agreement_to: str

    @staticmethod
    def from_json_file(file_path: str) -> Dict[str, "Tenant"]:
        """
        Load tenants from a JSON file and return a dictionary of Tenant instances.

        Args:
        ----
            file_path (str): Path to the JSON file with tenants.

        Returns:
        -------
            Dict[str, Tenant]: Loaded tenants.
        """
        data = None
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        assert isinstance(data, dict), "Expected a dictionary of tenants"
        return {key: Tenant(**tenant) for key, tenant in data.items()}


class TenantBlacklistEntry(BaseModel):
    """
    A blacklist entry for a tenant in the apartment management system.

    Attributes:
    ----------
        tenant: Full name.
        reason: Why the person is listed.
    """

    tenant: str
    reason: str

    @staticmethod
    def from_json_file(file_path: str) -> List["TenantBlacklistEntry"]:
        """
        Load tenant blacklist entries from a JSON file.

        Args:
        ----
            file_path (str): Path to the JSON file with blacklist entries.

        Returns:
        -------
            List[TenantBlacklistEntry]: Loaded blacklist entries.
        """
        data = None
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        assert isinstance(data, list), "Expected a list of blacklist entries"
        return [TenantBlacklistEntry(**entry) for entry in data]


class Transfer(BaseModel):
    """
    A transfer model representing a financial transaction in the apartment management system.

    Attributes:
    ----------
        amount_pln: Amount, negative for refunds.
        date: Transfer date.
        settlement_year: Year the payment refers to.
        settlement_month: Month the payment refers to.
        tenant: Tenant key.
        type: Optional kind, e.g. ``deposit``.
    """

    amount_pln: float
    date: str
    settlement_year: int | None
    settlement_month: int | None
    tenant: str
    type: str | None = None

    @staticmethod
    def from_json_file(file_path: str) -> List["Transfer"]:
        """
        Load transfers from a JSON file and return a list of Transfer instances.

        Args:
        ----
            file_path (str): Path to the JSON file with transfers.

        Returns:
        -------
            List[Transfer]: Loaded transfers.
        """
        data = None
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        assert isinstance(data, list), "Expected a list of transfers"
        return [Transfer(**transfer) for transfer in data]


class Bill(BaseModel):
    """
    A bill model representing a financial obligation in the apartment management system.

    Attributes:
    ----------
        amount_pln: Amount in PLN.
        date_due: Payment deadline.
        apartment: Apartment key.
        settlement_year: Year of the bill.
        settlement_month: Month of the bill.
        type: Kind, e.g. ``rent``.
    """

    amount_pln: float
    date_due: str
    apartment: str
    settlement_year: int
    settlement_month: int
    type: str

    @staticmethod
    def from_json_file(file_path: str) -> List["Bill"]:
        """
        Load bills from a JSON file and return a list of Bill instances.

        Args:
        ----
            file_path (str): Path to the JSON file with bills.

        Returns:
        -------
            List[Bill]: Loaded bills.
        """
        data = None
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        assert isinstance(data, list), "Expected a list of bills"
        return [Bill(**bill) for bill in data]


class ApartmentSettlement(BaseModel):
    """
    An apartment settlement model representing the financial summary for an apartment
    in a given month and year.

    Attributes:
    ----------
        key: Settlement identifier.
        apartment: Apartment key.
        month: Settlement month (1-12).
        year: Settlement year.
        total_due_pln: Amount due in PLN.
        total_transfers_pln: Amount already paid in PLN.
        balance_pln: Difference between payments and dues in PLN.
    """

    key: str
    apartment: str
    month: int
    year: int
    total_due_pln: float
    total_transfers_pln: float = 0.0
    balance_pln: float = 0.0


class TenantSettlement(BaseModel):
    """
    A tenant settlement model representing the financial summary for a tenant
    in a given month and year.

    Attributes:
    ----------
        tenant: Tenant name.
        apartment_settlement: Key of the apartment settlement.
        month: Settlement month (1-12).
        year: Settlement year.
        total_due_pln: Amount due in PLN.
        total_transfers_pln: Amount already paid in PLN.
        balance_pln: Difference between payments and dues in PLN.
    """

    tenant: str
    apartment_settlement: str
    month: int
    year: int
    total_due_pln: float
    total_transfers_pln: float = 0.0
    balance_pln: float = 0.0


class ApartmentEvent(BaseModel):
    """
    An apartment event model representing an event or issue related to an apartment.

    Attributes:
    ----------
        date: Event date.
        apartment: Apartment key.
        amount_pln: Related cost.
        tenant: Related tenant key.
        description: What happened.
        solved: Whether it is resolved.
    """

    date: str
    apartment: str
    amount_pln: float | None = None
    tenant: str | None = None
    description: str
    solved: bool = False

    @staticmethod
    def from_json_file(file_path: str) -> List["ApartmentEvent"]:
        """
        Load apartment events from a JSON file.

        Args:
        ----
            file_path (str): Path to the JSON file with apartment events.

        Returns:
        -------
            List[ApartmentEvent]: Loaded apartment events.
        """
        data = None
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
        assert isinstance(data, list), "Expected a list of apartment events"
        return [ApartmentEvent(**event) for event in data]
