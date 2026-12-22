//! Rank modulo m of a sparse integer matrix, streamed into Encabulator 2's integer-lattice
//! `SolutionModule`. Memory is O(cols^2) whatever the number of rows; rows never become dense
//! text.
//!
//! stdin: `rows cols modulus check`, then one line per row: `nnz c1 v1 c2 v2 ...` (0-based columns).
//! check = 1 also runs the module's soundness witness on every row after elimination.
//! stdout: `modular rank=R modulus=M sound=true|false|unchecked rows=N`.
use lattice::{module_elimination_workspace_size, SolutionModule};
use std::io::Read;

fn main() {
    let mut s = String::new();
    std::io::stdin().read_to_string(&mut s).unwrap();
    let mut it = s.split_ascii_whitespace().map(|x| x.parse::<i128>().unwrap());
    let rows = it.next().unwrap() as usize;
    let cols = it.next().unwrap() as usize;
    let p = it.next().unwrap();
    let check = it.next().unwrap() == 1;
    assert!(p >= 2, "modulus must be at least 2");
    let m = p as u128;
    let mut scratch = vec![0u128; module_elimination_workspace_size(cols).unwrap()];
    let mut module = SolutionModule::new(&mut scratch, cols, m).unwrap();
    let mut stored: Vec<Vec<(usize, u128)>> = Vec::new();
    let mut dense = vec![0u128; cols];
    let mut rank = 0usize;
    for _ in 0..rows {
        let nnz = it.next().unwrap() as usize;
        let mut row = Vec::with_capacity(nnz);
        for _ in 0..nnz {
            let c = it.next().unwrap() as usize;
            let v = it.next().unwrap().rem_euclid(p) as u128;
            assert!(c < cols, "column out of range");
            if v != 0 {
                row.push((c, v));
            }
        }
        if row.is_empty() || rank == cols {
            if check {
                stored.push(row);
            }
            continue;
        }
        for &(c, v) in &row {
            dense[c] = (dense[c] + v) % m;
        }
        if module.push_row(&dense).unwrap() != 1 {
            rank += 1;
        }
        for &(c, _) in &row {
            dense[c] = 0;
        }
        if check {
            stored.push(row);
        }
    }
    let sound = if check {
        let ok = stored.iter().all(|row| {
            for &(c, v) in row {
                dense[c] = (dense[c] + v) % m;
            }
            let r = module.check_row_soundness(&dense).unwrap();
            for &(c, _) in row {
                dense[c] = 0;
            }
            r
        });
        if ok { "true" } else { "false" }
    } else {
        "unchecked"
    };
    println!("modular rank={} modulus={} sound={} rows={}", rank, p, sound, rows);
}
