# A four-element obstruction to the proposed restricted-stack recurrence

[Original question / 原题](https://ecajournal.kms-ks.org/Volume2025/ECA2025_S2A18.pdf#page=6)

Let T be the top-to-bottom stack map avoiding 123 and 132, as in Owen Zhang, *The Order of the (123,132)-Avoiding Stack Sort*. Conjecture 4.5 in the published paper predicts that the one-pass sortable count at length four is four times that at length two. The final conjecture does not repeat the definition of a sorted endpoint. The introduction describes both West's identity endpoint and the generalized periodic endpoint. The recurrence fails under either reading. [Original preprint, §§1, 4](https://arxiv.org/html/2405.01854v1#S4) · [Published article](https://doi.org/10.54550/ECA2025V5S3R18)

Consider first reaching a periodic state after one pass. At length two both permutations already lie on a cycle. At length four Berlow's half-decreasing criterion, cited as Theorem 1.1, says precisely that the penultimate letter must be 1. The first input letter is always the last output letter. If 1 is not first in the input, then immediately before it can be pushed, all stacked letters except the bottom one must be popped: any two larger letters below 1 would create 123 or 132, regardless of their order. Once pushed, 1 stays on the stack until the final flush, since any proposed input with only 1 and the bottom letter beneath it cannot be the smallest of the three. Thus 1 is output in penultimate position precisely when it is not first in the input.

There are consequently 4!−3!=18 successful inputs at length four, against the predicted 4·2=8. If one counts *first* entry into a periodic orbit exactly on step one, the two counts at lengths four and two are instead 18−6=12 and 0, also incompatible. If one requires the literal identity output, the counts are 0 and 1: at length four 1 is always last or penultimate, while at length two the reversal map sends 21 to 12. Here 4>2·1+1, so this is an interior instance of the conjectured range. The attached check implements the forbidden-stack rule directly and finds periodic points by iteration. AI-assisted note for independent review.


## Reproduce

- `python batch4-stack-check.py`
