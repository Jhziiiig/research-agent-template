# Worked research task: which zero reading changed a load classification?

This fictional exercise starts with a saved model and ends with a decision. The records below are invented. Each row gives one raw reading, the zero reading immediately before that load, and a mass measured on a separate reference scale. All readings are in grams. The frozen model calls a load heavy when raw minus zero is at least 10 g. The reference calls it heavy at a measured mass of at least 10 g.

## Observation and distinguishing control

On development instrument A, the first load read 11 g with a zero of 2 g. The model called it light with that zero and heavy with the default zero of 0 g. Its measured reference mass was 9 g. The second load changed in the opposite direction, from light to heavy, and its measured mass was 11 g. These are two identified decisions from the same model.

If the current load's zero reading carries useful information, exchanging readings between loads on the same instrument should reduce correct classifications. If only the instrument's typical calibration matters, exchanging the same set within the instrument should preserve performance on average. Compare both explanations with the same raw readings, same reference masses, same threshold, and same model. The default-zero comparison alone cannot distinguish them.

## Rule fixed after A

Keep the formula, threshold, reference, and outcome fixed. Exchange zero readings within consecutive pairs in the recorded order. Evaluate on new loads from instruments B and C, each measured independently of A. Count each load once. Report each instrument as well as the pooled count. The swap changes the assignment of zeros and preserves their distribution within the instrument. No parameters are fitted in this exercise.

```pycon
>>> def heavy(raw, zero):
...     return raw - zero >= 10
>>> def assess(rows):
...     default_correct, current_correct, swapped_correct = [], [], []
...     for i, (raw, zero, reference) in enumerate(rows):
...         truth = reference >= 10
...         partner = i + 1 if i % 2 == 0 else i - 1
...         default_correct.append(heavy(raw, 0) == truth)
...         current_correct.append(heavy(raw, zero) == truth)
...         swapped_correct.append(heavy(raw, rows[partner][1]) == truth)
...     gains = sum(c and not d for c, d in zip(current_correct, default_correct))
...     losses = sum(d and not c for c, d in zip(current_correct, default_correct))
...     return sum(default_correct), sum(current_correct), sum(swapped_correct), gains, losses
>>> development = [(11, 2, 9), (9, -2, 11), (6, 2, 6), (14, -2, 14)]
>>> test_b = [(11, 2, 9), (9, -2, 11), (6, 2, 5), (14, -2, 15)]
>>> test_c = [(12, 3, 10.4), (8, -3, 11), (6, 3, 5), (14, -3, 16)]
>>> assess(development), assess(test_b), assess(test_c)
((2, 4, 2, 2, 0), (2, 4, 2, 2, 0), (3, 3, 3, 1, 1))

```

## Review and disposition

| Instrument | Loads | Default correct | Current correct | Exchanged correct | Gained vs default | Lost vs default |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A, selection | 4 | 2 | 4 | 2 | 2 | 0 |
| B, confirmation | 4 | 2 | 4 | 2 | 2 | 0 |
| C, confirmation | 4 | 3 | 3 | 3 | 1 | 1 |
| B + C, confirmation | 8 | 5 | 7 | 5 | 3 | 1 |

The current reading gave two more correct classifications than the exchanged readings on B and the same count on C. For current versus default the pooled gain was (7 − 5)/8 = 0.25 correct classifications per evaluated load. Across the two held-out instruments the observed differences were 2/4 and 0/4. Two independent instruments give little information about variation across a wider population of instruments. Counting eight loads as eight independent instruments would give misleading precision.

Retain load-specific calibration as a candidate for evaluation on more instruments. The evidence for a consistent advantage across instruments is mixed. The temperature explanation would require measurements of temperature and their relationship to reference error on the same loads. The present comparison cannot supply that evidence. Keep A's role as selection data when revisiting the result.
