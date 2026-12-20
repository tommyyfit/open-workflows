# Dataset Reconciliation: worked example

**Fictional input:** Left IDs 001, 002, 002, blank, 004; right IDs 001, 002, 005, blank; key 001 left=0 right missing.

**Expected review result:** Matched changed 001; quarantine all 002 and blank rows; only left 004 and right 005; left 5=1+1+3 and right 4=1+1+2.

**Do not activate solely for:** Reconcile card charges with bank transactions.
