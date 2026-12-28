// 4154. Permutation Difference Between Two Strings II
// https://leetcode.com/problems/permutation-difference-between-two-strings-ii/
// Weekly Contest 534

impl Solution {
    pub fn find_permutation_difference(s: String, t: String) -> i64 {
        let mut positions: [[Vec<usize>; 2]; 26] =
            std::array::from_fn(|_| [Vec::new(), Vec::new()]);

        for (i, b) in s.bytes().enumerate() {
            positions[(b - b'a') as usize][0].push(i);
        }
        for (i, b) in t.bytes().enumerate() {
            positions[(b - b'a') as usize][1].push(i);
        }

        positions
            .iter()
            .flat_map(|[p, q]| p.iter().zip(q))
            .map(|(&i, &j)| i.abs_diff(j) as i64)
            .sum()
    }
}
