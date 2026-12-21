//! Gap and obstruction with the Encabulator core: a checked kernel basis of J,
//! then membership of each basis vector in the column span of S, with witnesses.
//! stdin: `rows cols` and the entries of J, then the same for S.
use core2::elimination::{rank_with_certificate, rank_workspace_size, RankWorkspace};
use core2::solve::{check_inconsistency_witness, check_kernel_basis, check_solution,
                   nullspace_basis_into, prepare_linear_system, solve_into, SolveOutcome};
use core2::wide::{Rational128 as Q, Rational128Matrix as M};
use std::io::Read;

fn main() {
    let mut s = String::new();
    std::io::stdin().read_to_string(&mut s).unwrap();
    let v: Vec<i128> = s.split_ascii_whitespace().map(|x| x.parse().unwrap()).collect();
    let (jr, jc) = (v[0] as usize, v[1] as usize);
    let je: Vec<Q> = v[2..2 + jr * jc].iter().map(|&x| Q::from_i128(x)).collect();
    let o = 2 + jr * jc;
    let (sr, sc) = (v[o] as usize, v[o + 1] as usize);
    let se: Vec<Q> = v[o + 2..o + 2 + sr * sc].iter().map(|&x| Q::from_i128(x)).collect();
    let (j, sm) = (M::new(jr, jc, &je).unwrap(), M::new(sr, sc, &se).unwrap());
    assert_eq!(sr, jc);

    // Kernel of J with a checked basis.
    let need = rank_workspace_size(jr, jc).unwrap();
    let (mut a1, mut b1, mut c1) = (vec![0i128; need.integers], vec![0usize; need.indices], vec![Q::ZERO; need.rationals]);
    let rj = rank_with_certificate(j, RankWorkspace { integers: &mut a1, indices: &mut b1, rationals: &mut c1 }).unwrap();
    let r = rj.rank();
    let (mut lu, mut piv) = (vec![Q::ZERO; r * r], vec![0usize; r]);
    let sys_j = prepare_linear_system(j, rj, &mut lu, &mut piv).unwrap();
    let d = jc - r;
    let mut basis = vec![Q::ZERO; jc * d];
    nullspace_basis_into(&sys_j, &mut basis).unwrap();
    let bm = M::new(jc, d, &basis).unwrap();
    let ok = check_kernel_basis(&sys_j, bm, &mut vec![Q::ZERO; d * d], &mut vec![0usize; d]).unwrap();
    println!("J {}x{} rank={} kernel={} kernel_basis_checked={}", jr, jc, r, d, ok);

    // Membership of each kernel vector in span(S).
    let need = rank_workspace_size(sr, sc).unwrap();
    let (mut a2, mut b2, mut c2) = (vec![0i128; need.integers], vec![0usize; need.indices], vec![Q::ZERO; need.rationals]);
    let rs = rank_with_certificate(sm, RankWorkspace { integers: &mut a2, indices: &mut b2, rationals: &mut c2 }).unwrap();
    let rsr = rs.rank();
    let (mut lu2, mut piv2) = (vec![Q::ZERO; rsr * rsr], vec![0usize; rsr]);
    let sys_s = prepare_linear_system(sm, rs, &mut lu2, &mut piv2).unwrap();
    let (mut x, mut y, mut scratch) = (vec![Q::ZERO; sc], vec![Q::ZERO; sr], vec![Q::ZERO; rsr]);
    let (mut inside, mut outside, mut checked) = (0, 0, 0);
    for k in 0..d {
        let z: Vec<Q> = (0..jc).map(|i| basis[i * d + k]).collect();
        match solve_into(&sys_s, &z, &mut x, &mut y, &mut scratch) {
            Ok(SolveOutcome::Consistent) => { inside += 1; if check_solution(sm, &z, &x).unwrap() { checked += 1; } }
            Ok(SolveOutcome::Inconsistent) => {
                outside += 1;
                if check_inconsistency_witness(sm, &z, &y).unwrap() { checked += 1; }
                let support = y.iter().filter(|q| **q != Q::ZERO).count();
                println!("obstruction for kernel vector {}: support {} entries, checked", k, support);
            }
            Err(e) => println!("kernel vector {} refused: {:?}", k, e),
        }
    }
    println!("S rank={} | kernel vectors in span={} outside={} certificates_checked={}", rsr, inside, outside, checked);
}
