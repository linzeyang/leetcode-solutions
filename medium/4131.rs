// 4131. Decrypt the Message
// https://leetcode.com/problems/decrypt-the-message/
// Biweekly Contest 197

impl Solution {
    pub fn decrypt_message(s: String) -> String {
        let mut out: Vec<String> = Vec::new();

        for token in s.split(' ') {
            let (encrypted, key_str) = token.split_once('#').unwrap();

            let key = key_str
                .bytes()
                .fold(0u32, |acc, b| (acc * 10 + (b - b'0') as u32) % 26);

            let decrypted: String = encrypted
                .bytes()
                .map(|b| (b - b'a' + 26 - key as u8) % 26 + b'a')
                .map(|b| b as char)
                .collect();

            out.push(decrypted);
        }

        out.join(" ")
    }
}
