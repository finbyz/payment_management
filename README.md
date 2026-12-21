# Payment Management for ERPNext

Payment Management adds one report to ERPNext: **Accounts Payable with Payment Management**. It shows the same outstanding supplier bills as the standard Accounts Payable report, and lets you tick the bills you want to pay today, see the total against your bank balance, and create the payment documents in one click.

Full guide: [Payment Management for ERPNext](https://finbyz.tech/erpnext/apps/accounts-payable-payment-management-report)

## Who it is for

Finance heads, owners and accounts teams who decide each day or week which supplier invoices to pay, and who want that decision to turn straight into draft payments for the accounts team to check and submit.

## The problem it solves

The standard Accounts Payable report tells you what you owe, but it does not help you choose what to pay. In most companies the payment list is prepared in a spreadsheet, checked against the bank balance by hand, and then each Payment Entry is typed again in ERPNext. This report keeps the whole step inside ERPNext.

## What the app adds

- **One new Script Report** in the Payment Management module, built on ERPNext's own Accounts Payable logic, so ageing, party filters and outstanding amounts match the standard report.
- **A checkbox on every row.** Rows without a voucher, and rows with nothing outstanding, cannot be ticked.
- **Summary cards at the top.** Selected Amount always shows the total of the ticked bills. When you pick a Company Bank Account in the filters, the report also shows that account's Bank Balance (from its ledger) and the Remaining Balance after the selected payments.
- **Two extra filters.** Company Bank Account, for the balance cards, and Due Entries (on by default), which limits the list to bills due on or before the report date.
- **Create Payment Entry** in the Action menu. On version 16 the app first asks for the Mode of Payment, then makes one draft Payment Entry per supplier, with every ticked bill of that supplier added as a reference and allocated in full. Purchase Invoices and Journal Entries can both be selected.
- **Create Payment Request** in the same menu. On version 16 it also asks for the Mode of Payment, then makes one outward Payment Request for each ticked Purchase Invoice. Journal Entries are skipped here.
- **Clear results.** After each action a message lists every document created, with links to the supplier, the bill and the new payment document, plus any errors.

All other filters work the same as in the standard Accounts Payable report. On version 16 that includes the single Ageing Range field (for example 30, 60, 90, 120) and Age as on.

Payment documents are only saved as drafts. Nothing is submitted, so your normal checks and approvals still apply.

## Installation

Use the branch that matches your ERPNext version:

```bash
cd ~/frappe-bench
bench get-app https://github.com/finbyz/payment_management --branch version-16
bench --site your-site install-app payment_management
bench --site your-site migrate
```

For ERPNext version 15 use `--branch version-15`, for version 14 use `--branch version-14`. On Frappe Cloud, add the app from the [Marketplace](https://cloud.frappe.io/marketplace/apps/payment_management).

## Set-up

1. In Company, set the **Default Bank Account**. New Payment Entries are paid from this account.
2. Mode of Payment: on version 16 you pick it in a dialog each time. On version 14 and 15 the app always uses a Mode of Payment named **E payment**, so create it if you do not have one. New Payment Entries get the reference number RTGS with today's date, and you can change it on the draft before you submit. If a Payment Entry workflow is active, version 16 sets the draft to the workflow's first state.
3. Make sure your users have one of these roles: Accounts User, Accounts Manager, Purchase User or Auditor.

## First use

1. Search for **Accounts Payable with Payment Management** in the awesome bar and open the report.
2. Choose the company and, if you want the balance cards, the Company Bank Account.
3. Tick the bills you want to pay. Watch Selected Amount and Remaining Balance as you go.
4. Open **Action** and choose Create Payment Entry or Create Payment Request (on version 16, pick the Mode of Payment and confirm).
5. Open the links in the message, check each draft, and submit it when it is right.

## Supported versions

| ERPNext | Branch |
| --- | --- |
| Version 16 | `version-16` |
| Version 15 | `version-15` |
| Version 14 | `version-14` |

## Licence

GNU General Public License v3. See [license.txt](license.txt).

## Documentation and support

- Guide: [Payment Management for ERPNext](https://finbyz.tech/erpnext/apps/accounts-payable-payment-management-report)
- More open-source apps: [ERPNext apps by FinByz](https://finbyz.tech/erpnext/apps)
- Help with set-up or changes: [contact FinByz](https://finbyz.tech/contact)

Built and maintained by [FinByz Tech](https://finbyz.tech/erpnext), an ERPNext partner founded in 2016.
