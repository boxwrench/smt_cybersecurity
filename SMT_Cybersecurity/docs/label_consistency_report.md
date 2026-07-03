# Label consistency report

Comparison of the shipped `Normal/Attack` column in the raw SWaT
attack dataset against the `Label` column derived from
`List_of_attacks_Final_fixed.csv` time windows by
`scripts/join_SWaT_List_of_attacks.py`.

- Total rows: 449918
- Unique shipped label values (verbatim): ['A ttack', 'Attack', 'Normal']
- Rows where normalized labels disagree: 3859 (0.8577%)

## Cross-tabulation (shipped rows x derived columns)

```
Label        Attack  Normal
shipped_raw                
A ttack          37       0
Attack        50725    3859
Normal            0  395297
```

## Disagreements by attack window

```
Attack #
(no attack window)    3859
```

## Interpretation status

Explanations for these disagreements are NOT asserted here. Each
cluster needs joint domain/ML review (known candidates from the
literature: attack effects persisting past labeled end times, and
attacks with no physical impact). Tracked in
`domain_knowledge/assumptions_and_gaps.md`.
