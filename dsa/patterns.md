<!-- Format: #number Name | pattern | when I see ___ → I do ___ | solved alone / needed hint / saw solution -->

## Concepts

Big-O | concept | loop inside a loop over n = O(n²); constants are dropped | -

List costs | concept | insert(0) shifts every item = O(n); append adds to the end = O(1) | -

LC #1929 Concatenation of Array | concatenation array | doubling the array length by adding the an integer array to itself | solved alone

## Two pointers

LC #344 Reverse String | two pointers | reverse a list in place → pointers at both ends, swap, move inward while left < right | needed hint

LC #125 Valid Palindrome | two pointers | ignore junk while comparing ends → skip non-alnum on each side (with i < j guard), compare lowercase, move inward | needed hint

LC #26 Remove Duplicates from Sorted Array | two pointers (slow/fast, same direction) | remove duplicates in place from a sorted array → read pointer scans pairs, write pointer marks last unique; on a new value: write += 1, copy it to nums[write]; return write + 1 | needed hint

LC #977 Squares of a Sorted Array | two pointers (opposite ends) + fill from the back | sorted array with negatives → biggest squares sit at the ENDS; compare both ends, put the bigger square in the last empty slot, move that pointer in; loop while left <= right (middle element still needs a slot) | needed hint

LC #167 Two Sum II | two pointers (opposite ends) | sorted array + find a pair with a target sum → L at start, R at end; sum too big → R moves left, too small → L moves right, equal → return (1-based) | solved alone

## Hash set / hash map

LC #217 Contains Duplicate | hash set | "have I seen this before?" → loop: if x in seen → return True, else seen.add(x); return False after the loop (set lookup O(1), list lookup O(n)) | solved alone.

LC #1 Two Sum | hash map (dict) | find two numbers that add to target, return indices → for i, x in enumerate(nums): need = target - x; if need in seen → return [seen[need], i]; else seen[x] = i (key = number, value = index; check before store) | needed hint

LC #383 Ransom Note | hash map (counting) | "can I build A from the letters of B?" → count B with counts[ch] = counts.get(ch, 0) + 1; for each ch in A: if counts.get(ch, 0) == 0 → False, else counts[ch] -= 1; end → True | solved alone

LC #242 Valid Anagram | hash map (counting) | same letters, same amounts? → if lengths differ → False; count s (+1), spend t (−1), False if a count is already 0; end → True (same as #383 + a length check) | needed help (googled)

LC #1 Two Sum redo | hash map value → index | check (target − n) in seen FIRST, then store n → one pass O(n), [3,3] works | redo from blank: level 0 ✅ (was ⭕ since W3)

## Sliding window

LC #121 Best Time to Buy and Sell Stock | sliding window (two pointers, same direction) | max profit, buy before sell → L = buy day, R = sell day; if prices[R] < prices[L]: L = R (cheaper buy), else best = max(best, prices[R] - prices[L]); R moves every step | needed hint

LC #643 Maximum Average Subarray I | sliding window (fixed size k) | best sum/average of k neighbours → sum the first k once; slide: window_sum += nums[i] - nums[i - k]; track max; divide by k once at the end (O(n), not O(n·k)) | solved alone / needed hint

## Prefix sum

LC #1480 Running Sum of 1d Array | prefix sum | each answer = previous answer + current number → keep a running total | solved alone (logic), hint on syntax

LC #724 Find Pivot Index | prefix sum | "equal sums on both sides of an index" → compute total once, walk once: R -= x, compare, L += x | needed hints (guided paper step)

## Stack

Stack (built) | stack = LIFO | top = end of list, so push/pop/peek are O(1) (nothing shifts); pop/peek on empty → raise IndexError; reuse is_empty() for the check | solved alone (paper step first)

LC #20 Valid Parentheses | stack + dict | "brackets must close in the right ORDER" → push openers, on a closer check the top against dict[closer]; check empty before popping; valid only if the stack is empty at the end | counting fails on "([)]" | solved alone / needed hint

#20 redo (Design B) | stack + dict opener→closer | push the closer you EXPECT (pairs[ch]); on a closer: empty → False, popped top ≠ ch → False; key the dict by what you're holding | blank redo needed level 3 (vocabulary table)

LC #155 Min Stack | two stacks | "O(1) min after pops" → keep a 2nd stack of mins: push when value ≤ current min, pop when the leaving value == its top | one variable loses the old min when overwritten | level 1 (trace showed the bug; the idea was mine)

LC #155 Min Stack redo | two stacks | push to min stack when value ≤ its top, pop it when the leaving value == its top; helpers take the stack as a parameter | redo from blank: level 0 ✅ (~15 min); runtime % is noise, Big-O is the measure

## Linked list

Linked list (built) | head + Node(value, next) | prepend O(1): new.next = head THEN head = new (never drop the only pointer); append O(n): walk until current.next is None; visit all: until current is None | opposite of a Python list (insert(0) O(n), append O(1)) | used a site for syntax

LC #206 Reverse Linked List | pointer reversal (prev / current / saved) | "reverse in place" → loop while current: saved = current.next, current.next = prev, prev = current, current = saved; return prev | each step peels one box off the front and prepends it to the reversed list | idea mine (prepend onto a new list), needed the trace for the flip column

LC #141 Linked List Cycle | hash set of NODES | "does it loop back?" → walk; if current in seen → True; seen.add(current); reach None → False | store the node, not the value (values can repeat without a cycle); can't use length (no end in a cycle) | idea mine (level 1: node vs value) | O(1)-space slow/fast version → W13

LC #21 Merge Two Sorted Lists | dummy node + tail pointer | "merge two sorted lists" → dummy = ListNode(); tail = dummy; while both: attach the smaller head to tail.next, advance that list, tail = tail.next; then tail.next = list1 or list2 (the leftover); return dummy.next | dummy avoids a special case for the first node | \_\_\_

## Recursion

Recursion (built) | base case + smaller call | "solve n using the answer for n−1 or the rest of the list" → if base case: return answer; else return combine(first, f(rest)) | no base case → RecursionError | fib loop bug: a = b then b = a + b overwrites a → a, b = b, a + b

LC #509 Fibonacci | recursion vs loop | recursive fib recomputes the same calls → ~O(2ⁿ); loop with a, b = b, a + b → O(n) time, O(1) space; memoise (dict) → O(n) = DP preview

## Binary Search

LC #704 Binary Search | two pointers that jump halfway | sorted + "find it fast" → left, right = 0, n−1; while left <= right: mid; equal → return; too small → left = mid + 1; too big → right = mid − 1; return −1 | mid ± 1 because mid was already checked (else infinite loop); <= because one element can still be left | O(log n): 1,000,000 items ≈ 20 steps | when not found, left = insert position (→ LC 35)

LC #35 Search Insert Position | binary search | "where would target go?" → LC 704 code, but return left instead of −1 (when the loop ends, left = first index whose value is > target) | predicted from LC 704's trace | level 0

LC #74 Search a 2D Matrix | binary search ×2 | sorted matrix → binary search the rows on matrix[mid][0]; when it ends, bottom = last row whose first ≤ target (LC 35 idea); then LC 704 inside that row → O(log m + log n) | v1 was a row loop O(m + log n) | len(matrix) = rows, not all cells | looked at snippets for ideas, v2 written myself

LC #704 redo | wrote recursion with slicing first → indexes counted from the slice (returned 1 not 4), slicing = O(n) copies → fixed with low/high passed into the recursion | loop = O(1) space, recursion = O(log n) stack | loop version → Monday review

LC #35 redo | paper trace correct, but code had left = mid / right = mid (infinite loop) and return left + 1 → matched code back to the table: mid ± 1, return left

## Insertion Sort

Insertion sort: key = arr[i], walk j left from i−1 while j >= 0 and arr[j] > key, shift right; key goes to j + 1 (loop overshoots by one). O(n²), O(n) if already sorted, in place, stable. [help L3]

## Merge Sort

Merge sort: base case len <= 1; mid = len // 2; sort each half (keep the return); merge = two fingers i, j, take the smaller (<= for stable), then extend both leftovers. O(n log n) time, O(n) extra space, stable, returns a new list. [help L3, VS Code agent]

merge sort = split, sort halves, merge with 2 fingers (<= keeps it stable)

## Quick Sort

Quick sort (Lomuto): pivot = array[high]; i = low − 1 marks the end of the "≤ pivot" zone; j scans low..high−1, if array[j] <= pivot: i += 1, swap i and j; finally swap the pivot into i + 1 and return it. Recurse on low..p−1 and p+1..high while low < high. O(n log n) average, O(n²) worst (already sorted + last-element pivot), in place, not stable. [help \_\_\_]

quicksort = partition (pivot lands at final index), recurse on both sides

## Intervals

LC #56 Merge Intervals | sort + compare with the last merged | "overlapping ranges" → intervals.sort(key=lambda x: x[0]); for start, end in intervals: if not merged or start > merged[-1][1] → append [start, end], else merged[-1][1] = max(merged[-1][1], end) | after sorting, an overlap can only be with the LAST merged interval, so one loop replaces the double loop; max() because [1,10] + [2,3] must stay 10; `not merged` must come first in the `or` (empty list → IndexError) | O(n log n) for the sort | needed hint (sort step + empty-list guard)

## Binary Trees

Binary tree traversal | recursion, node is None → [] | "visit every node" → preorder = node, left, right; inorder = left, node, right; postorder = left, right, node | the base case is the empty tree; the only thing that changes is where [node.value] goes | O(n) | lamp for preorder

LC #226 Invert Binary Tree | recursion on both children | "mirror the tree" → if node is None: return; swap node.left and node.right; invert(node.left); invert(node.right); return node | the swap and the two calls can go in either order, since each node's children are swapped exactly once | O(n) | lamp: count nodes

LC #100 Same Tree | recursion on two trees at once | "are these two trees equal?" → both None: True; one None: False; else values equal AND same(left, left) AND same(right, right) | the two None checks must come first, before touching .value | O(n) | lamp: root-only compare
