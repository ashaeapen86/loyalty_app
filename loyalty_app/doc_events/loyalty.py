import frappe
from frappe.utils import nowdate


def apply_loyalty_points(doc, method):
    customer = get_customer_from_doc(doc)

    if not customer:
        return

    rules = frappe.get_all(
        "Loyalty Rule",
        filters={
            "transaction_type": doc.doctype,
            "is_active": 1,
            "valid_from": ["<=", nowdate()],
            "valid_to": [">=", nowdate()]
        },
        fields=["name", "points_type", "points"]
    )

    for rule in rules:
        points = rule.points if rule.points_type == "Earn" else -rule.points
        create_ledger_entry(doc, customer, points)


def create_ledger_entry(doc, customer, points):
    last_balance = frappe.db.sql("""
        SELECT balance FROM `tabLoyalty Ledger`
        WHERE customer=%s
        ORDER BY creation DESC LIMIT 1
    """, customer)

    last_balance = last_balance[0][0] if last_balance else 0
    new_balance = last_balance + points

    ledger = frappe.get_doc({
        "doctype": "Loyalty Ledger",
        "customer": customer,
        "date": nowdate(),
        "voucher_type": doc.doctype,
        "voucher_no": doc.name,
        "points": points,
        "balance": new_balance,
        "remarks": f"{doc.doctype} processed"
    })
    ledger.insert(ignore_permissions=True)

    update_customer_balance(customer, new_balance)


def update_customer_balance(customer, balance):
    frappe.db.set_value(
        "Customer",
        customer,
        "custom_loyalty_points_balance",
        balance
    )


def get_customer_from_doc(doc):
    # Sales Invoice
    if doc.doctype == "Sales Invoice":
        return doc.customer

    # Payment Entry (Customer only)
    elif doc.doctype == "Payment Entry":
        if doc.party_type == "Customer":
            return doc.party

    return None