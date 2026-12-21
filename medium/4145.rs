// 4145. Count Subarrays With Exactly Two Equal Endpoints
// https://leetcode.com/problems/count-subarrays-with-exactly-two-equal-endpoints/
// Biweekly Contest 198

use std::collections::HashSet;

impl Solution {
    pub fn count_subarrays(nums: Vec<i32>) -> i32 {
        let mut out = 0;
        let mut seen: HashSet<i32> = HashSet::new();

        for &num in &nums {
            if seen.contains(&num) {
                out += 1;
            } else {
                seen.insert(num);
            }
        }

        out
    }
}
