// Copyright (c) 2026, CodeAce and contributors
// For license information, please see license.txt

frappe.query_reports["Loyalty Ledger Report"] = {
	"filters": [
        {
            fieldname: "customer",
            label: "Customer",
            fieldtype: "Link",
            options: "Customer"
        },
        {
            fieldname: "from_date",
            label: "From Date",
            fieldtype: "Date"
        },
        {
            fieldname: "to_date",
            label: "To Date",
            fieldtype: "Date"
        },
        {
            fieldname: "voucher_type",
            label: "Voucher Type",
            fieldtype: "Select",
            options: "\nSales Invoice\nPurchase Invoice\nPayment Entry"
        }
    ]
};
