//! Rank of an integer matrix with Encabulator 2's own Rust routines.
//!
//! stdin: `rows cols modulus`, then the entries row by row.
//! modulus 0: exact rank with a verified certificate (core, checked 128-bit rationals).
//! modulus p: rank modulo p with the integer-lattice SolutionModule (at most 4,096 columns).
use core2::elimination::{rank_with_certificate, rank_workspace_size, RankWorkspace};
use core2::wide::{Rational128 as Q, Rational128Matrix};
use lattice::{module_elimination_workspace_size, SolutionModule};
use std::io::Read;

fn main() {
    let mut s = String::new();
    std::io::stdin().read_to_string(&mut s).unwrap();
    let v: Vec<i128> = s.split_ascii_whitespace().map(|x| x.parse().unwrap()).collect();
    let (rows, cols, p) = (v[0] as usize, v[1] as usize, v[2]);
    let data = &v[3..];
    assert_eq!(data.len(), rows * cols, "expected rows*cols entries");
    if p == 0 {
        let entries: Vec<Q> = data.iter().map(|&x| Q::from_i128(x)).collect();
        let a = Rational128Matrix::new(rows, cols, &entries).unwrap();
        let need = rank_workspace_size(rows, cols).unwrap();
        let mut ints = vec![0i128; need.integers];
        let mut idx = vec![0usize; need.indices];
        let mut rats = vec![Q::ZERO; need.rationals];
        let ws = RankWorkspace { integers: &mut ints, indices: &mut idx, rationals: &mut rats };
        match rank_with_certificate(a, ws) {
            Ok(c) => println!("exact rank={} certified=true", c.rank()),
            Err(e) => println!("exact refused={:?}", e),
        }
    } else {
        let m = p as u128;
        let mut scratch = vec![0u128; module_elimination_workspace_size(cols).unwrap()];
        let mut module = SolutionModule::new(&mut scratch, cols, m).unwrap();
        let reduced: Vec<Vec<u128>> =
            data.chunks(cols).map(|r| r.iter().map(|&x| x.rem_euclid(p) as u128).collect()).collect();
        let rank = reduced.iter().filter(|r| module.push_row(r).unwrap() != 1).count();
        let sound = reduced.iter().all(|r| module.check_row_soundness(r).unwrap());
        println!("modular rank={} modulus={} sound={}", rank, p, sound);
    }
}
