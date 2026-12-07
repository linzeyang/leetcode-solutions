// 4134. K-Step Array Simulation
// https://leetcode.com/problems/k-step-array-simulation/
// Weekly Contest 531

impl Solution {
    pub fn simulate_array(nums: Vec<i32>, k: i32) -> Vec<i32> {
        let mut nums = nums;

        for _ in 0..k {
            let mut updated = nums.clone();

            for (idx, &num) in nums.iter().enumerate() {
                if idx > 0 && num > nums[idx - 1] {
                    updated[idx] += 1;
                }
                if idx < nums.len() - 1 && num <= nums[idx + 1] {
                    updated[idx] -= 1;
                }
            }

            nums = updated;
        }

        nums
    }
}
