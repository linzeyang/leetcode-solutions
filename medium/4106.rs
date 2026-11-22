// 4106. Find Mismatched Segments Between Two Strings
// https://leetcode.com/problems/find-mismatched-segments-between-two-strings/
// Weekly Contest 527

impl Solution {
    pub fn find_mismatched_segments(s1: String, s2: String) -> Vec<Vec<String>> {
        let mut out: Vec<Vec<String>> = Vec::new();
        let mut temp1: Vec<char> = Vec::new();
        let mut temp2: Vec<char> = Vec::new();

        let s1 = s1.chars().collect::<Vec<char>>();
        let s2 = s2.chars().collect::<Vec<char>>();

        for (idx, letter) in s1.iter().enumerate() {
            if *letter != s2[idx] {
                temp1.push(*letter);
                temp2.push(s2[idx]);
            } else if !temp1.is_empty() {
                out.push(
                    vec![temp1.iter().collect::<String>(),
                    temp2.iter().collect::<String>()]
                );
                temp1.clear();
                temp2.clear();
            }
        }

        if !temp1.is_empty() {
            out.push(
                vec![temp1.iter().collect::<String>(),
                temp2.iter().collect::<String>()]
            );
        }

        out
    }
}
