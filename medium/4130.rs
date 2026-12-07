// 4130. Time Needed to Receive Candy
// https://leetcode.com/problems/time-needed-to-receive-candy/
// Biweekly Contest 197

impl Solution {
    pub fn candy_distribution(num_adults: i32, num_children: i32) -> i32 {
        let mut num_adults = num_adults;
        let mut num_children = num_children;
        let mut time = 0;

        while true {
            let mut stock = 8;

            if num_adults >= 4 {
                num_adults -= 4;
            } else {
                stock += 4 - num_adults;
                num_adults = 0;
            }

            if stock > num_children {
                break;
            }
            num_children -= stock;
            time += 5;
        }

        time
    }
}
