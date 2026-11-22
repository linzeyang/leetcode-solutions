// 2124. Check if All A's Appears Before All B's
// https://leetcode.com/problems/check-if-all-as-appears-before-all-bs/
// Weekly Contest 274

impl Solution {
    pub fn check_string(s: String) -> bool {
        let mut idx_a = -1;
        let mut idx_b = -1;

        for (idx, letter) in s.chars().enumerate() {
            if letter == 'a' {
                idx_a = idx as i32;
            } else if letter == 'b' && idx_b == -1 {
                idx_b = idx as i32;
            }
        }

        idx_b == -1 || idx_a < idx_b
    }
}
