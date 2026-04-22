# Copyright (c) 2026, CodeAce and contributors
# For license information, please see license.txt

import frappe

def execute(filters=None):
    columns = [
        "Date:Date:120",
        "Customer:Link/Customer:150",
        "Voucher Type:Data:150",
        "Voucher No:Data:150",
        "Points:Int:100",
        "Balance:Int:100",
        "Remarks:Data:200"
    ]

    conditions = "1=1"

    if filters.get("customer"):
        conditions += f" AND customer = '{filters.get('customer')}'"

    if filters.get("from_date"):
        conditions += f" AND date >= '{filters.get('from_date')}'"

    if filters.get("to_date"):
        conditions += f" AND date <= '{filters.get('to_date')}'"

    if filters.get("voucher_type"):
        conditions += f" AND voucher_type = '{filters.get('voucher_type')}'"

    data = frappe.db.sql(f"""
        SELECT date, customer, voucher_type, voucher_no, points, balance, remarks
        FROM `tabLoyalty Ledger`
        WHERE {conditions}
        ORDER BY date ASC
    """, as_dict=1)

    return columns, data