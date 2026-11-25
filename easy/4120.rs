// 4120. Count Dominant Elements
// https://leetcode.com/problems/count-dominant-elements/
// Weekly Contest 529

impl Solution {
    pub fn count_dominant_elements(nums: Vec<i32>) -> i32 {
        if nums.len() == 1 {
            return 1;
        }

        let mut out = 0;

        for (idx, &num) in nums.iter().enumerate() {
            if idx == 0 {
                out += (num >= nums[idx + 1]) as i32;
            } else if idx == nums.len() - 1 {
                out += (num >= nums[idx - 1]) as i32;
            } else {
                out += (2 * num >= nums[idx - 1] + nums[idx + 1]) as i32;
            }
        }

        out
    }
}
