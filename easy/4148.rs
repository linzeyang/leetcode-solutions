// 4148. Total Character Score
// https://leetcode.com/problems/total-character-score/
// Weekly Contest 533

impl Solution {
    pub fn calculate_score(word: String, chars: String, limits: Vec<i32>) -> i32 {
        let mut counter: [i32; 26] = [0; 26];

        for b in word.bytes() {
            counter[(b - b'a') as usize] += 1;
        }

        chars
            .bytes()
            .zip(limits)
            .map(|(b, limit)| limit.min(counter[(b - b'a') as usize]))
            .sum::<i32>()
    }
}
