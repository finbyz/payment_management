from erpnext.accounts.report.accounts_receivable.accounts_receivable import (
	ReceivablePayableReport as _ReceivablePayableReport,
)
from frappe import qb
from frappe.utils import getdate


class ReceivablePayableReport(_ReceivablePayableReport):
	"""ERPNext 16 Accounts Payable, plus the "Due Entries" filter.

	When Due Entries is ticked, only ledger entries due on or before the report date
	(or with no due date) are shown.
	"""

	def prepare_ple_query(self):
		super().prepare_ple_query()

		if self.filters.get("due_entries"):
			ple = qb.DocType("Payment Ledger Entry")
			self.ple_query = self.ple_query.where(
				(ple.due_date <= self.filters.get("report_date")) | ple.due_date.isnull()
			)

	def get_invoice_details(self):
		super().get_invoice_details()

		if self.filters.get("due_entries"):
			report_date = getdate(self.filters.get("report_date"))
			self.invoice_details = type(self.invoice_details)(
				(name, d)
				for name, d in self.invoice_details.items()
				if not d.get("due_date") or getdate(d.get("due_date")) <= report_date
			)
