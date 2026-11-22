// 3105. Longest Strictly Increasing or Strictly Decreasing Subarray
// https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/
// Weekly Contest 392

impl Solution {
    pub fn longest_monotonic_subarray(nums: Vec<i32>) -> i32 {
        let mut max_inc = 1;
        let mut current_inc = 1;
        let mut max_dec = 1;
        let mut current_dec = 1;

        for idx in 1..nums.len() {
            if &nums[idx] > &nums[idx - 1] {
                current_inc += 1;

                max_dec = max_dec.max(current_dec);
                current_dec = 1;
            } else if &nums[idx] < &nums[idx - 1] {
                current_dec += 1;

                max_inc = max_inc.max(current_inc);
                current_inc = 1;
            } else {
                max_inc = max_inc.max(current_inc);
                current_inc = 1;

                max_dec = max_dec.max(current_dec);
                current_dec = 1;
            }
        }

        max_inc = max_inc.max(current_inc);
        max_dec = max_dec.max(current_dec);

        max_inc.max(max_dec)
    }
}
