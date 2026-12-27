//! Golden-hash guard for the determinism anchors (seed 42).
//!
//! Runs the built `alife-core` binary and asserts the two hashes that the whole
//! Rust <-> Python <-> machine bit-identity claim rests on. If either assertion
//! fails, the simulation's behaviour changed: do NOT just update the constant --
//! re-validate against the Python reference first (see README.md / VALIDATION.md).

use std::process::Command;

/// `alife-core run 42 100` -> state hash after 100 ticks of seed 42.
const EXPECTED_STATE_HASH: &str = "a2bb005395f79766";
/// `alife-core pop` -> hash of the 50-agent initial population for seed 42.
const EXPECTED_POPULATION_HASH: &str = "2f59d3550af7cf2f";

/// Run the binary with `args` and return the value printed on the `<label>: <hex>` line.
fn hash_from(args: &[&str], label: &str) -> String {
    let out = Command::new(env!("CARGO_BIN_EXE_alife-core"))
        .args(args)
        .output()
        .expect("failed to launch the alife-core binary");
    let stdout = String::from_utf8_lossy(&out.stdout);
    assert!(
        out.status.success(),
        "alife-core {:?} exited with {}\nstdout:\n{}\nstderr:\n{}",
        args,
        out.status,
        stdout,
        String::from_utf8_lossy(&out.stderr)
    );
    let prefix = format!("{}:", label);
    let mut values = stdout
        .lines()
        .filter_map(|l| l.trim().strip_prefix(prefix.as_str()))
        .map(|v| v.trim().to_string());
    let value = values
        .next()
        .unwrap_or_else(|| panic!("no `{}` line in output of alife-core {:?}:\n{}", prefix, args, stdout));
    assert!(
        values.next().is_none(),
        "more than one `{}` line in output of alife-core {:?}:\n{}",
        prefix,
        args,
        stdout
    );
    value
}

#[test]
fn state_hash_seed42_100_ticks() {
    assert_eq!(
        hash_from(&["run", "42", "100"], "state_hash"),
        EXPECTED_STATE_HASH,
        "state_hash for `run 42 100` drifted from the documented anchor"
    );
}

#[test]
fn population_hash_seed42() {
    assert_eq!(
        hash_from(&["pop"], "population_hash"),
        EXPECTED_POPULATION_HASH,
        "population_hash for `pop` (seed 42) drifted from the documented anchor"
    );
}
