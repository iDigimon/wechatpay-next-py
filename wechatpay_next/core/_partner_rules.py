"""Reconcile partner-only fields after structural validation."""

import re

from ..exceptions import RequestError, ResponseError

_RETURN = "v3.partner.ecommerce.subsidies.return"
_PASSPORT = "IDENTIFICATION_TYPE_OVERSEA_PASSPORT"
_GOVERNMENT = "SUBJECT_TYPE_GOVERNMENT"
_INSTITUTION = "SUBJECT_TYPE_INSTITUTIONS_CLONED"
_MICRO = "SUBJECT_TYPE_MICRO"
_ENTERPRISE = "SUBJECT_TYPE_ENTERPRISE"
_CREDIT_CODE = re.compile(r"[0-9ABCDEFGHJKLMNPQRTUWXY]{18}")


def _opening_subject(subject):
    kind = subject["subject_type"]
    if kind in (_ENTERPRISE, "SUBJECT_TYPE_INDIVIDUAL"):
        number = subject["business_licence_info"]["licence_number"]
        if not (number.startswith("9") and _CREDIT_CODE.fullmatch(number)) and not (
            kind == "SUBJECT_TYPE_INDIVIDUAL" and re.fullmatch(r"[0-9]{15}", number)
        ):
            raise RequestError("invalid licence_number for subject_type")
    elif kind == _MICRO:
        code = subject["assist_prove_info"]["store_address_code"]
        if not re.fullmatch(r"[0-9]+", code):
            raise RequestError("invalid store_address_code")
    else:
        certificate = subject["certificate_info"]
        category = certificate["cert_type"]
        if (kind == _INSTITUTION) != (category == "CERTIFICATE_TYPE_2388") or (
            kind == _GOVERNMENT and category != "CERTIFICATE_TYPE_2389"
        ):
            raise RequestError("invalid cert_type for subject_type")
        if category != "CERTIFICATE_TYPE_2400" and not _CREDIT_CODE.fullmatch(
            certificate["cert_number"]
        ):
            raise RequestError("invalid cert_number for cert_type")


def _opening_identity(kind, contact, identity):
    if contact["contact_type"] == "SUPER":
        if kind == _MICRO:
            raise RequestError("invalid contact_type for micro merchant")
        if (
            contact["contact_id_doc_type"] != _PASSPORT
            and "contact_id_doc_copy_back" not in contact
        ):
            raise RequestError("missing contact_id_doc_copy_back")
    if identity.get("id_holder_type") == "SUPER":
        if kind not in (_GOVERNMENT, _INSTITUTION):
            raise RequestError("invalid id_holder_type for subject_type")
        return
    for field in (
        "identification_type",
        "identification_name",
        "identification_number",
        "identification_front_copy",
    ):
        if field not in identity:
            raise RequestError(f"missing identification_info.{field}")
    document = identity["identification_type"]
    if kind in (_MICRO, _GOVERNMENT) and document != "IDENTIFICATION_TYPE_IDCARD":
        raise RequestError("invalid identification_type for subject_type")
    if document != _PASSPORT and "identification_back_copy" not in identity:
        raise RequestError("missing identification_back_copy")
    if kind == _ENTERPRISE and "identification_address" not in identity:
        raise RequestError("missing identification_address")
    if contact["contact_type"] == "LEGAL":
        if contact["name"] != identity["identification_name"]:
            raise RequestError("inconsistent contact_info.name")
        if (
            "id_card_number" in contact
            and contact["id_card_number"] != identity["identification_number"]
        ):
            raise RequestError("inconsistent contact_info.id_card_number")


def _limit(data, field, maximum):
    if len(data.get(field, ())) > maximum:
        raise RequestError(f"too many entries in {field}")


def _opening(values):
    subject = values["subject_info"]
    identity = values["identification_info"]
    _opening_subject(subject)
    _opening_identity(subject["subject_type"], values["contact_info"], identity)
    _limit(subject, "special_operation_list", 5)
    for industry in subject.get("special_operation_list", ()):
        _limit(industry, "operation_copy_list", 5)
    _limit(subject.get("finance_institution_info", {}), "finance_license_pics", 5)
    _limit(values, "ubo_info_list", 3 if identity.get("owner") is True else 4)
    addition = values.get("addition_info", {})
    _limit(addition, "confirm_mchid_list", 20)
    _limit(addition, "business_addition_pics", 5)


def _subsidy_account(data, error):
    sources = data["from"]
    if len(sources) != 1 or sources[0]["amount"] != data["amount"]:
        raise error("expected one subsidy return source covering the full amount")
    return sources[0]["account"]


def partner_request(op, values):
    """Check conditional opening documents and subsidy funding before signing."""
    if op["id"] == "v3.partner.openingConfirmations.create":
        _opening(values)
    elif op["id"] == _RETURN and "from" in values:
        _subsidy_account(values, RequestError)


def partner_response(op, data, params):
    """Reconcile any reported source with the return amount and chosen account."""
    if op["id"] == _RETURN and "from" in data:
        account = _subsidy_account(data, ResponseError)
        if "from" in params and params["from"][0]["account"] != account:
            raise ResponseError("unexpected subsidy return account")
