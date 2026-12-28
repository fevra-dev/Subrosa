# Niche privacy features: what the side-branch texts suggest building

Written 2026-12-28. **A list to choose from: nothing here is decided or started.** Each item needs the operator's choice, then its own ADR and
grill (ADR-0002 allows only its four crates, and `subrosa-enf` came in through ADR-0013). Tags: `[measured]` ran here, `[documented]` in the
text named, `[assumed]` neither.

**Recommendation: build 1, then 2.** They are small, need no new dependency, and have a fault that a test can catch. Leave 5 and 6 alone.

| # | Feature | Learned from | What it does | New dependency | Size |
|---|---|---|---|---|---|
| 1 | `subrosa-pad` (crate) | Nikitin et al. 2019 | Pads a message to a declared set of sizes, inside the encryption, and refuses one that does not fit | none | small |
| 2 | `rounds` (command in `tools/`) | Danezis 2003 | From crowd, traffic and number of contacts: how many messages until the contacts show | none | small |
| 3 | `check` for printer dots | Richter et al. 2018 | Says whether a colour scan carries yellow tracking dots | an image reader, or PPM input only | medium |
| 4 | Append-only log with proofs | CONIKS 2015 | Lets an outsider prove that a log was changed or shown differently to two people | none (`sha2` is there) | medium |
| 5 | `check` and `scrub` for camera sensor noise | Lukáš et al. 2006 | The same as `subrosa-enf`, for pictures | yes | large |
| 6 | Timed release | Rivest et al. 1996 | Opens at a date | a network of key holders | large |

## 1. `subrosa-pad`

- **Need.** The suite told people to use "fixed-length padding" and gave no rule. By size alone 45 to 87% of real files are unique; padding that
  costs about 3% leaves 3 to 8% `[documented]`.
- **Shape.** Two types: `OneSize(n)` for a known set of messages, and `FewSizes` (Padmé) for files. `pad` returns an error when a message does
  not fit `OneSize`; it never grows the size silently, because the exception is what gives a message away.
- **Test that can fail.** A yes and a no must come out equal in length; every length from 1 to 2,000,000 must fall in the paper's sizes and cost
  at most 12% (11.63% at 129 bytes `[measured]`, `.fable/canon-2026-12-28/contacts_and_sizes.log`).
- **Preconditions to state.** Pad before encrypting; the cipher must authenticate the padding; count and timing still show; no compression of
  secret and foreign text together.
- **Question for the grill.** Does it serve a cell in the taxonomy (ADR-0002 rule 2 wants one)? `[assumed]` A11, safeguards.

## 2. `rounds`

- **Need.** "Use a mixnet" sounds like an answer. In the paper's model five regular contacts among 1,000 users show after 52 to 115 messages
  `[measured]`. A threat model should state that number instead of "strong anonymity".
- **Shape.** One function and one command, standard library only; the formula is equation 6 of the paper, checked by simulation.
- **Risk.** A number looks exact. Print it as an order of magnitude, together with the assumptions.

## 3. Printer dots

- DEDA, by the paper's authors, already reads and masks them `[documented]`. Recommend it; the suite now does.
- Only worth building if it can run where DEDA cannot, or as one `check` over a folder of scans. Vet DEDA first (`/stack-vet`).

## 4. Append-only log with proofs

- This is the `auditlog` that ADR-0002 put off to ADR-0003: inside one process it proves nothing, because an insider rewrites the whole chain.
  CONIKS adds what was missing: publish the head to several outsiders, so that two versions can be compared.
- It belongs in ADR-0003, not in a new one. The library part is the inclusion proof and the consistency proof; who the outsiders are is the system.

## 5 and 6. Not now

- **Sensor noise.** The enf work is the warning: `scrub` passed its own tests, and 10 of 19 real files could still be dated (ADR-0013 on branch
  `enf-detect-refuse`). Pictures are harder, and nobody here has a set of cameras to test with. State the limit: use a camera
  that never took a picture tied to you, or take none.
- **Timed release.** It depends on people or a network to hold the keys, which is the trusted party this suite removes. It is also the reverse
  of erasure: what is sent out cannot be called back.
