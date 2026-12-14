// 2086. Minimum Number of Food Buckets to Feed the Hamsters
// https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/
// Biweekly Contest 66

impl Solution {
    pub fn minimum_buckets(hamsters: String) -> i32 {
        if hamsters.len() == 1 {
            return if hamsters == "H" { -1 } else { 0 };
        }

        let mut ham_list: Vec<u8> = hamsters.into_bytes();
        let n = ham_list.len();
        let mut out = 0;

        for idx in 0..n {
            if ham_list[idx] == b'.' || ham_list[idx] == b'F' {
                continue;
            }

            if idx == 0 {
                if ham_list[idx + 1] == b'H' {
                    return -1;
                }
                ham_list[idx + 1] = b'F';
                out += 1;
            } else if idx == n - 1 {
                if ham_list[idx - 1] == b'H' {
                    return -1;
                }
                if ham_list[idx - 1] == b'.' {
                    ham_list[idx - 1] = b'F';
                    out += 1;
                }
            } else if ham_list[idx - 1] == b'H' && ham_list[idx + 1] == b'H' {
                return -1;
            } else if ham_list[idx - 1] != b'F' {
                if ham_list[idx + 1] == b'.' {
                    ham_list[idx + 1] = b'F';
                    out += 1;
                } else if ham_list[idx - 1] == b'.' {
                    ham_list[idx - 1] = b'F';
                    out += 1;
                }
            }
        }

        out
    }
}
