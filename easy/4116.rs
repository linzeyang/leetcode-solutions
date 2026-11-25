// 4116. Assign Umbrella on Rainy Days
// https://leetcode.com/problems/assign-umbrella-on-rainy-days/
// Biweekly Contest 196

impl Solution {
    pub fn assign_umbrella(rain: Vec<i32>) -> Vec<String> {
        let mut alice = 0;
        let mut bob = 0;

        let mut out: Vec<String> = Vec::new();

        for (idx, &rainy) in rain.iter().enumerate() {
            if rainy == 1 {
                if idx == rain.len() - 1 || rain[idx + 1] == 0 || alice > bob {
                    bob += 1;
                    out.push("Bob".to_string());
                } else {
                    alice += 1;
                    out.push("Alice".to_string());
                }
            } else {
                out.push("None".to_string());
            }
        }
        out
    }
}
