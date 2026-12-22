// 4149. Sum of Subarray Extremum Ratios III
// https://leetcode.com/problems/sum-of-subarray-extremum-ratios-iii/
// Weekly Contest 533

impl Solution {
    pub fn extremum_ratio_sum(nums: Vec<i32>) -> i64 {
        let mut out = 0i64;
        let mut current = nums[0];
        let mut section = 1i64;

        for idx in 1..nums.len() {
            if nums[idx] == current {
                section += 1i64;
            } else {
                out += (1 + section) * section / 2;
                current = nums[idx];
                section = 1i64;
            }
        }

        out += (1 + section) * section / 2;

        out
    }
}
