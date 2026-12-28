// 4153. Maximum Reachable Level
// https://leetcode.com/problems/maximum-reachable-level/
// Weekly Contest 534

impl Solution {
    pub fn max_level(x: i32, fast_rate: i32, slow_rate: i32, t: i32) -> i32 {
        if x >= 70 {
            return (x + t / slow_rate).min(100);
        }

        if t / fast_rate >= 70 - x {
            return (70 + (t - (70 - x) * fast_rate) / slow_rate).min(100);
        }

        return x + t / fast_rate;
    }
}
