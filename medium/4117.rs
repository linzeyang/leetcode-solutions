// 4117. Minimum Range After Sum Operations
// https://leetcode.com/problems/minimum-range-after-sum-operations/
// Biweekly Contest 196

impl Solution {
    pub fn min_range(a: i32, b: i32, c: i32) -> i32 {
        let mut nums: Vec<i32> = vec![a, b, c];
        nums.sort_unstable();

        while nums[2] - nums[0] > nums[1] {
            nums[2] = nums[0] + nums[1];
        }

        nums[2] - nums[0]
    }
}
