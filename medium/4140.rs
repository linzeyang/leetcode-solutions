// 4140. Count Pairs With Equal Digit Sum and Index Gap
// https://leetcode.com/problems/count-pairs-with-equal-digit-sum-and-index-gap/
// Weekly Contest 532

impl Solution {
    pub fn count_pairs(nums: Vec<i32>, d: i32) -> i64 {
        let sums: Vec<usize> = nums
            .iter()
            .map(|num| {
                num.to_string()
                    .bytes()
                    .map(|byte| (byte - b'0') as usize)
                    .sum()
            })
            .collect();
        let mut counts: Vec<i32> = vec![0; sums.iter().max().copied().unwrap_or(0) + 1];
        let mut out: i64 = 0;
        let d = d as usize;

        for (idx, &value) in sums.iter().enumerate() {
            if idx >= d {
                counts[sums[idx - d]] += 1;
            }

            out += counts[value] as i64;
        }

        out
    }
}
