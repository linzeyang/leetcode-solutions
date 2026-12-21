// 4144. Sum of Subarray Extremum Ratios I
// https://leetcode.com/problems/sum-of-subarray-extremum-ratios-i/
// Biweekly Contest 198

impl Solution {
    pub fn extremum_ratio_sum(nums: Vec<i32>) -> f64 {
        let mut out = 0.0;

        for (idx, &num) in nums.iter().enumerate() {
            let mut mx = num;
            let mut mn = num;
            out += 1.0;

            for jdx in idx + 1..nums.len() {
                mx = mx.max(nums[jdx]);
                mn = mn.min(nums[jdx]);
                out += mx as f64 / mn as f64;
            }
        }

        out
    }
}
