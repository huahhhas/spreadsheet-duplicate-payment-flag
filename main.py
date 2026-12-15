import os

ENTRY = 'Catch duplicate payments before you pay twice (Sheets/Excel)\n\nIn D2, drag down. A vendor, B amount, C date:\n=SUMPRODUCT(($A$2:$A$6=A2)*($B$2:$B$6=B2)*(ABS($C$2:$C$6-C2)<=7))>1\nIt counts same vendor + amount within 7 days; a row counts itself, so >1 means a twin exists.\n\nVendor | Amount | Date       | D\nAcme   | 120.00 | 2026-01-03 | TRUE\nAcme   | 120.00 | 2026-01-05 | TRUE\nAcme   | 120.00 | 2026-02-01 | FALSE\nBeta   |  80.00 | 2026-01-04 | FALSE\nBeta   |  80.00 | 2026-01-20 | FALSE\n\nWhen: before paying hundreds of invoices — filter D to TRUE and review only those pairs, instead of eyeballing sorted lists for an hour.\n\nChecklist:\n- Extend every $ range to your last row, or twins below it stay hidden.\n- Amounts stored as text ("120") never match numbers: fix with VALUE.\n- Dates must be real dates, not text, or ABS() errors or lies.\n- Blank vendor+amount rows match each other: fill or delete them first.\n- Legit weekly same-amount payments also flag TRUE: review, never auto-delete.\n'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
