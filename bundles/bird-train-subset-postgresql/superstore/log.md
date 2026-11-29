# Bundle change log

## 2026-11-23

- **Build** run `bird-train-subset-postgresql-2026-11-23b`.
- Benchmark: bird-train-subset-postgresql; database file SHA-256 `654f9054fb0ae9ef393de2d6543baae6fe3e02026920546d0c711eecc3522042`.
- LLM mode: live; model: kit.deepseek-v4-flash.
- Pipeline code: `0562d4a4a09a`; profile: `kord`.
- Model answers taken from the SQLite build `bird-train-subset-2026-11-23b` of this database (pipeline/twin.py): 163; requests without a matching answer there, asked the model: 0.
- column-claim (accepted): 69
- column-claim (candidate): 24
- concept (candidate): 3
- dictionary-entry (accepted): 43
- gap (candidate): 5
- relationship (accepted): 8
- rule (candidate): 3
- table-claim (candidate): 16
- Rule `rules/original-price-from-sales-and-discount` published once for 4 tables of the same structure, from the extractions `rules/original-price-from-sales-and-discount`, `rules/original-price-from-sales-and-discount-2`, `rules/original-price-from-sales-and-discount-3`, `rules/original-price-from-sales-and-discount-4`.
- Rule `rules/total-cost-of-products` published once for 4 tables of the same structure, from the extractions `rules/total-cost-of-products`, `rules/total-cost-of-products-2`, `rules/total-cost-of-products-3`, `rules/total-cost-of-products-4`.
- Rule `rules/negative-profit-deficiency` published once for 4 tables of the same structure, from the extractions `rules/deficiency-if-profit-is-negative`, `rules/negative-profit-deficiency`, `rules/negative-profit-deficiency-2`, `rules/negative-profit-deficiency-3`.
- Frozen: bundle SHA-256 `7a028e4adbae59843c3852070756e8a790451d849017f758ef72b38d72a44491` over 43 files (excluding this log).
