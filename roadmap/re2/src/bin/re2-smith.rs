//! Smith normal form with a transformation log, then independent replay.
//! stdin: `rows cols` and the entries.
use lattice::{construct_smith_log, verify_smith_log, IntegerMatrix, TransformStep};
use std::io::Read;
use std::time::Instant;

fn main() {
    let mut s = String::new();
    std::io::stdin().read_to_string(&mut s).unwrap();
    let v: Vec<i128> = s.split_ascii_whitespace().map(|x| x.parse().unwrap()).collect();
    let (r, c) = (v[0] as usize, v[1] as usize);
    let e = &v[2..2 + r * c];
    let m = IntegerMatrix::new(r, c, e).unwrap();
    let limit = 2_000_000;
    let mut diag = vec![0i128; r.min(c)];
    let mut scratch = vec![0i128; r * c];
    let mut log = vec![TransformStep::PADDING; limit];
    let t = Instant::now();
    match construct_smith_log(m, &mut diag, &mut scratch, &mut log, limit) {
        Ok(sum) => {
            let t1 = t.elapsed().as_secs_f64();
            let ok = verify_smith_log(m, &diag, &log[..sum.steps], &mut scratch, limit);
            let nonunit: Vec<i128> = diag.iter().copied().filter(|&d| d != 0 && d.abs() != 1).collect();
            println!("{}x{} smith rank={} steps={} construct={:.2}s verified={:?} nonunit_divisors={:?}",
                     r, c, sum.rank, sum.steps, t1, ok.map(|x| x.is_some()), nonunit);
        }
        Err(err) => println!("{}x{} smith refused={:?} after {:.2}s", r, c, err, t.elapsed().as_secs_f64()),
    }
}
