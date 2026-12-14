// 3360. Stone Removal Game
// https://leetcode.com/problems/stone-removal-game/
// Biweekly Contest 144

impl Solution {
    pub fn can_alice_win(n: i32) -> bool {
        if n < 10 {
            return false;
        }

        let mut n = n;
        let mut target = 10;
        let mut is_alice = true;

        while n >= target {
            n -= target;
            target -= 1;
            is_alice = !is_alice;
        }

        !is_alice
    }
}
