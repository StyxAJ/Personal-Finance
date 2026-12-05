# LC 704 redo, Sat 5 Dec (paper table first, code matches, run output 4 and -1)

nums = [-1,0,3,5,9,12]

## target 9 -> 4
| left | right | mid | nums[mid] | compare | next |
|---|---|---|---|---|---|
| 0 | 5 | 2 | 3 | < | left 3, right 5 |
| 3 | 5 | 4 | 9 | = | return 4 |

## target 2 -> -1
| left | right | mid | nums[mid] | compare | next |
|---|---|---|---|---|---|
| 0 | 5 | 2 | 3 | > | left 0, right 1 |
| 0 | 1 | 0 | -1 | < | left 1, right 1 |
| 1 | 1 | 1 | 0 | < | left 2, right 1 |

Help level: none for the code. The last two rows of the target-2 table needed a prompt.
