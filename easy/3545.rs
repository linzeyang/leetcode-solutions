// 3545. Minimum Deletions for At Most K Distinct Characters
// https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/
// Weekly Contest 449

impl Solution {
    pub fn min_deletion(s: String, k: i32) -> i32 {
        let mut counter: [i32; 26] = [0; 26];

        for letter in s.bytes() {
            counter[(letter - b'a') as usize] += 1;
        }

        let keep = k.clamp(0, 26) as usize;

        counter.sort_unstable();

        counter[..26 - keep].iter().sum()
    }
}
