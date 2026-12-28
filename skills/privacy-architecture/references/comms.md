# Communications Privacy

> *"Privacy in an open society also requires cryptography. If I say something, I want it heard only by those for whom I intend it."*
> — Eric Hughes, A Cypherpunk's Manifesto (1993)

> *"Cypherpunks are actively engaged in making the networks safer for privacy. We are defending our privacy with cryptography, with anonymous mail forwarding systems, with digital signatures, and with electronic money."*
> — Hughes (1993)

---

## Threat Model for Communications

Before selecting a protocol, establish what must be hidden:

| Property | What it hides | Protocol layer |
|---|---|---|
| **Confidentiality** | Message content | Encryption (AES, ChaCha20) |
| **Integrity** | Message tampering | MAC (HMAC, Poly1305) |
| **Authentication** | Sender identity | Digital signature (Ed25519) |
| **Forward secrecy** | Past messages if key compromised | Ephemeral key exchange (X3DH, DH ratchet) |
| **Break-in recovery** | Future messages if key compromised | Double Ratchet algorithm |
| **Sender anonymity** | Who sent the message | Mixnets, onion routing |
| **Receiver anonymity** | Who received the message | Anonymous routing, PIR |
| **Message existence** | That a message was sent at all | Cover traffic, steganography |
| **Timing** | When the message was sent | Batching, delays, cover traffic |
| **Volume** | How much was communicated | One fixed size, or padding to few sizes (§Length) |
| **Future decryption (HNDL)** | Content recorded today, decrypted by a future quantum adversary | Hybrid PQ key agreement (ML-KEM + X25519) |

**Use the standard words for the lower rows** (Pfitzmann & Hansen, v0.34, 2010), because each asks for a different mechanism:

- **Unlinkability:** the attacker cannot tell whether two things (messages, actions, people) are related.
- **Anonymity:** the attacker cannot sufficiently identify the person within a set of people, the *anonymity set*. No set, no anonymity.
- **Undetectability:** the attacker cannot tell whether the message exists at all.
- **Unobservability:** undetectable to everyone not involved, *and* anonymous even towards the others who are.

A mixnet without cover traffic gives unlinkability, not undetectability: everyone still sees that you sent something. Write the word you mean in the requirement.

Most protocols provide the first three. Forward secrecy is table stakes for modern security. The lower properties (sender/receiver anonymity, message existence) require architectural solutions beyond encryption.

The global passive adversary is the *design baseline*, not an exotic case: IETF BCP 188 (RFC 7258, 2014) makes this normative — pervasive monitoring is an attack, and protocol designs must mitigate it. A comms threat model that treats bulk collection as unlikely is out of date by standards-body consensus, not just by cypherpunk conviction.

---

## Signal Protocol

The gold standard for end-to-end encrypted messaging. Used in Signal, WhatsApp, Google Messages (RCS), Facebook Messenger (secret mode), Wire.

**Components:**

### X3DH (Extended Triple Diffie-Hellman) — Session Establishment
```
Keys per user:
  IK: Identity key (long-term signing key)
  SPK: Signed prekey (medium-term; rotated ~weekly)
  OPK: One-time prekey (single-use; batch published)

Session key establishment:
  DH1 = DH(IK_Alice, SPK_Bob)
  DH2 = DH(EK_Alice, IK_Bob)        [EK = ephemeral key]
  DH3 = DH(EK_Alice, SPK_Bob)
  DH4 = DH(EK_Alice, OPK_Bob)       [if OPK available]
  SK  = KDF(DH1 || DH2 || DH3 || DH4)
```
**Properties:** Mutual authentication; forward secrecy; deniability (neither party can prove the other sent anything).

**Superseded in deployment by PQXDH (2023):** Signal replaced X3DH with **PQXDH** — the same construction with an **ML-KEM-1024 encapsulation hybridized alongside the X25519 exchanges**, so the session secret is safe unless *both* the classical and post-quantum problems fall. Formally verified (USENIX Security 2024). Recommend PQXDH semantics for any new session-establishment design; X3DH remains the reference for understanding the shape.

### Double Ratchet — Ongoing Messaging
Two ratchets chained:
- **Diffie-Hellman ratchet:** New DH exchange per message direction change → new chain key
- **Symmetric-key ratchet:** New message key per message from current chain key

**Properties:**
- **Forward secrecy:** Old message keys deleted after use — past messages safe if current key compromised
- **Break-in recovery (post-compromise security):** After a compromise, the next DH ratchet step heals the session — future messages are safe
- **Post-quantum ratcheting (Oct 2025 — the "Triple Ratchet"):** Signal added **SPQR (Sparse Post-Quantum Ratchet)** in parallel with the DH ratchet — chunked ML-KEM key material woven through the session so forward secrecy and break-in recovery hold against a quantum adversary too, not just session establishment. Deployed in libsignal; transparent to applications
- **Out-of-order delivery:** Each message has an independent key; can decrypt out of sequence

**Implementation:**
```rust
// Using libsignal-protocol-rust
use libsignal_protocol::*;

// Session store, identity store, prekey store needed
let session_cipher = SessionCipher::new(
    &mut session_store,
    &mut identity_store,
    &address,
    &mut csprng
);

let ciphertext = session_cipher.encrypt(&message).await?;
let plaintext = session_cipher.decrypt(&ciphertext).await?;
```

**Libraries:**
- `libsignal-client` (Rust/Java/TypeScript) — Signal's official cross-platform library
- `signal-protocol` (JavaScript) — web implementation

---

## Onion Routing / Tor

**Architecture:** Messages are wrapped in layers of encryption and routed through a circuit of relay nodes. Each node decrypts one layer and forwards to the next — no single node sees both source and destination.

```
Alice → [Encrypt for Exit] → [Encrypt for Middle] → [Encrypt for Guard]
                                                              ↓
                                                    Guard node (knows Alice, not destination)
                                                              ↓
                                                    Middle node (knows neither)
                                                              ↓
                                                    Exit node (knows destination, not Alice)
                                                              ↓
                                                         Destination
```

**Properties:**
- Guard node knows sender, not destination
- Exit node knows destination, not sender
- Middle node knows neither
- End-to-end encryption hides content from exit node (when destination uses HTTPS/TLS)

**Limitations:**
- **Traffic analysis:** Global adversary observing both Alice's ISP and the destination can correlate timing to deanonymize
- **Exit node attacks:** Exit node sees plaintext if destination doesn't use TLS
- **Timing correlation:** High-bandwidth flows are easier to correlate
- **Bridge enumeration:** Tor bridges (unlisted entry nodes) help against censorship; don't help against global adversaries

**Use for privacy suite:**
- RPC call privacy for Solana: `torsocks solana transfer ...`
- API requests from autonomous agents when anonymity matters
- Git repository access without revealing IP

**Onion services (.onion):** Both sender and receiver are anonymous. Used for: hidden services, SecureDrop (journalism), privacy-preserving APIs.

---

## Mixnets

> *"A technique based on public key cryptography is presented that allows an electronic mail system to hide who a participant communicates with as well as the content of the communication — in spite of an unsecured underlying telecommunication system."*
> — David Chaum, "Untraceable Electronic Mail, Return Addresses, and Digital Pseudonyms" (1981), *Communications of the ACM 24(2)*

**Concept (Chaum, 1981):** Messages are batched, encrypted in layers, and shuffled. Even a global adversary observing all traffic cannot link input messages to output messages.

**Chaum Mixnet:**
```
Alice  ──→┐                      ┌──→ Bob
           │  Mix (batch+shuffle) │
Carol ──→┤  (Re-encrypt all)    ├──→ Dave
           │  Output in random    │
Eve   ──→┘  order               └──→ Frank
```

**vs. Tor:**
- Mixnet: stronger anonymity (batch + delay defeats traffic analysis); higher latency
- Tor: lower latency (streaming); vulnerable to traffic analysis by global adversary

**Production mixnets:**
- `Nym` (NymTech): production mixnet with nym tokens; application SDK available
- `Loopix` / `Sphinx`: academic state-of-the-art mixnet protocol
- `Katzenpost`: Panoramix successor; research-grade

**What a mixnet does not hide: habits.** The *statistical disclosure attack* (Danezis 2003) never traces a message. It notes who receives something in each round in which Alice sends, averages over many rounds, and her regular correspondents rise out of the crowd. The paper calls it "computationally cheap", and it relies on nothing about the mix except that it unlinks messages. So:
- Persistent, regular contact over months is the exposure, not the single message. Estimate the number of rounds, not only the size of the crowd. In the paper's own simple model (Alice sends one message a round, everyone else picks recipients evenly) our simulation gives:

  | Messages per round | Users | Alice's contacts | Rounds until about 3 in 4 contacts are found | Until nearly all |
  |---|---|---|---|---|
  | 100 | 1,000 | 5 | 52 | 115 |
  | 1,000 | 10,000 | 5 | 80 | 116 |
  | 100 | 1,000 | 20 | 454 | 1,021 |

  One message a day to five people is a matter of months. Ten times the users and ten times the traffic hardly help. Real people do not write evenly, so take these as the order of magnitude (`.fable/canon-2026-12-28/contacts_and_sizes.py`).
- Our reading, not the paper's (it does not discuss cover traffic): send at a constant rate, with dummies when there is nothing to say, so that "Alice is sending" carries no information. Sending only when there is something to say is what feeds the attack.
- Prefer a drop both sides visit on a fixed schedule over direct delivery.

**The crowd is part of the mechanism.** "Anonymity loves company" (Dingledine & Mathewson 2006): new users make existing users safer even if they never talk to each other. Two consequences for design: a private network used by one organization identifies that organization, and every privacy option splits the crowd into smaller ones. Ship one good default instead of a settings page.

**Relevant to:** High-sensitivity agent communications (inter-agent messaging in multi-agent fleets); low-bandwidth channel metadata hiding (cover traffic + mixnet for the submission layer).

---

## DC-nets: anonymity without a relay to trust

**Concept (Chaum, 1988):** Each pair of participants shares a secret random bit per round. Everyone publishes the sum (XOR) of their shared bits, and the one who wants to speak flips theirs. The shared bits cancel in the total, so the message appears, and nothing shows who sent it. There is no relay to subpoena, compromise or watch.

```
A–B share 1, B–C share 0, A–C share 1. B wants to send 1.
  A publishes 1⊕1 = 0      B publishes 1⊕0⊕1 = 0      C publishes 0⊕1 = 1
  Total: 0⊕0⊕1 = 1  → a 1 was sent; every single announcement looks random
```

**Strength:** Unconditional with one-time shared keys: no computing power breaks it. With keys agreed by public-key cryptography it is only as strong as that cryptography, so it falls under "harvest now, decrypt later" below.

**Limits, all from the paper itself:**
- **Collusion follows the key graph.** Remove the keys the colluders know; you are anonymous only within the group you are still connected to. In a ring, your two neighbours can expose you. If everybody shares a key with everybody, it takes all the others.
- **Anyone can jam it anonymously.** Chaum: "In a sense, this problem has no solution". Catching the jammer means opening disputed rounds. This is the main practical obstacle.
- **Cost:** everyone transmits in every round, and two senders in one round collide and must retry.

**Use when:** a small, fixed, known group (a board, a newsroom, a set of signers) must publish something without any member or operator learning who. Not for open membership or large groups; use a mixnet there.

**Do not build your own for production.** Later designs mostly add ways to catch jammers (Franck & van de Graaf 2014).

---

## Hiding that you are talking at all

| Approach | Text | What it teaches |
|---|---|---|
| Imitate a permitted protocol | *The Parrot Is Dead* (Houmansadr, Brubaker & Shmatikov 2013) | Fails. SkypeMorph, StegoTorus and CensorSpoofer, which imitate protocols such as Skype and HTTP, were recognized by a weak local observer from a single session. The authors call unobservability by imitation "fundamentally flawed": the censor needs a few discrepancies, the imitator must match everything, including errors |
| Run the permitted protocol | the same paper's recommendation | Carry the data inside a real implementation of a real service, so there is no imitation to get wrong |
| Hide the message in a stream that is not secret | *Chaffing and Winnowing* (Rivest 1998) | Send each bit twice, once with a valid authentication code and once, as its opposite, with an invalid one. Only the key holder can tell which is real. Nothing is encrypted |

**Design rule:** when a requirement says "indistinguishable from normal traffic", ask *which program really produces this traffic?* If the answer is "ours, imitating it", reject the requirement or change the design.

**What chaffing is for today:** the lesson, not the bandwidth. Rivest's point was political: a ban on encryption, or a duty to hand over decryption keys, does not reach confidentiality built from authentication alone. Do not deploy it to escape a legal duty without legal advice; the paper is an argument, not a defence.

---

## Length: what the size gives away

Encryption hides the words, not how many there are. Nikitin, Barman, Lueks, Underwood, Hubaux & Ford (*Reducing Metadata Leakage from Encrypted Files and Communication with PURBs*, 2019) measured it: by size alone, 87% of 191,000 YouTube videos, 83% of 56,000 Ubuntu packages and 45% of 848,000 files from users' hard drives were the only one of their size. Padding to a small block (512 bytes, a Tor cell) changed almost nothing for most of them.

**Choose in this order:**
1. **Few possible messages** (yes or no, a vote, an alert, a status): make all of them exactly one size. Any difference is the message.
2. **Short text:** one size that fits nearly all, and split what is longer. For lengths under 100 bytes the rule below still leaves 33 different sizes.
3. **Files and everything large:** round the length up so that only the leading digits are left (the paper's *Padmé*). It costs at most 12%, about 3% on average in their data, and brought the share of unique sizes down to 3% for the videos and the packages and 8% for the files.

```
padme(L):                  # L is the length in bytes, 2 or more
  E = floor(log2(L))
  S = floor(log2(E)) + 1
  mask = 2^(E - S) - 1
  return (L + mask) AND NOT mask
```

**What it does not do:** it hides the size of one object, not how many there are or when they are sent. A folder of 40 padded files is still 40 files. Eight per cent of those files stayed unique.

**Mistakes that undo it:** padding after encryption, where it can be seen and cut off, instead of inside; padding whose length the receiver does not authenticate; and compressing secret text together with text an attacker can choose, which puts the secret back into the size (the CRIME and BREACH attacks).

**Relevant to:** backups, whistleblower uploads, agent messages with a fixed set of commands, and any encrypted API whose answers differ in size by case.

## Deniability: proof for you, not for others

*Off-the-Record Communication, or, Why Not To Use PGP* (Borisov, Goldberg & Brewer 2004) starts from ordinary talk: you know who is speaking, and nobody can prove afterwards what was said. A PGP signature does the opposite and leaves lasting proof of authorship.

**How OTR does it:** messages carry a MAC, not a signature. Both sides hold the same MAC key, so Bob knows Alice wrote it, but could have made it himself. OTR then *publishes* used MAC keys, so anyone could have forged old messages.

**What it does not do:**
- It is cryptographic deniability only. Screenshots, server logs, a seized phone and a witness are still evidence.
- One signature anywhere undoes it. If the application signs messages, exports a signed transcript, or keeps an attributable audit log, deniability is gone.

**Conflict to raise early:** deniability and audit duties oppose each other. Decide per channel, and write it down (LINDDUN calls the threat *non-repudiation*; see `skills/threat-model-privacy/references/linddun-crosswalk.md`).

---

## Key transparency: is that really your contact's key?

End-to-end encryption is only as good as the directory that hands out keys. A provider, or whoever compels it, can hand you a false key and read everything. Comparing safety numbers closes this, and few people do it.

**CONIKS (Melara et al. 2015):** the provider regularly signs and publishes one tamper-evident structure holding all its name-to-key bindings. Your own device checks that the entry for *you* is right. A provider that shows different people different keys must sign two versions, which is lasting proof against it. Names in the directory stay hidden.

**What it gives:** detection, not prevention. The false key works until somebody's device checks, and an alert that nobody acts on protects nobody.

**State (checked 2026-12-28):** WhatsApp (Auditable Key Directory, 2023; runs without user action) and Apple iMessage (Contact Key Verification) have deployed it. The IETF architecture is still a draft (`draft-ietf-keytrans-architecture-13`, 3 December 2026), so do not cite it as a standard.

**Use when:** you design any service that distributes other people's public keys. For a few high-risk contacts, compare safety numbers in person as well.

---

## When the endpoint is the wiretap: client-side scanning

*Bugs in Our Pockets* (Abelson, Anderson, Bellovin, Benaloh, Blaze, Callas, Diffie, Landau, Neumann, Rivest, Schiller, Schneier, Teague & Troncoso 2021) answers the proposal to scan content on the device before it is encrypted. Its finding: this is "bulk intercept, albeit automated and distributed". It "neither guarantees efficacious crime prevention nor prevents surveillance".

**Why it belongs in a design review:** no protocol in this file defends against it. The encryption works, and the text has already been read. The same holds for any component that sees plaintext on the device: a keyboard, a screen recorder, an AI assistant with screen access, an analytics SDK.

**Ask of every client:**
1. What reads content before encryption or after decryption, and where can it send anything?
2. Who controls the list it matches against, and can the user see that the list changed?
3. Can the purpose be widened by a server-side change, without a new release?

If 3 is yes, treat the messages as readable by whoever controls that server.

---

## Forward Secrecy Reference

**Why it matters:** If an attacker records encrypted traffic today and obtains your long-term key later, they can decrypt all past traffic — unless forward secrecy is used.

**Ephemeral key exchange:** Generate a fresh DH key pair per session. Session key derived from ephemeral × peer key. Delete ephemeral key immediately after use — past session keys cannot be derived from long-term keys.

**Implementations:**
```
TLS 1.3:    Mandatory ephemeral DH (ECDHE) — forward secrecy by default
TLS 1.2:    Forward secrecy only with ECDHE or DHE cipher suites
            (NOT RSA key exchange — static RSA doesn't provide FS)
Signal:     X3DH + Double Ratchet → per-message forward secrecy
OTR:        Per-session FS; predecessor to Signal Protocol
Noise Protocol Framework: General-purpose protocol framework with FS patterns
```
---

## Post-Quantum Readiness — Harvest Now, Decrypt Later

Forward secrecy has a blind spot: it protects past traffic against *key* compromise, not against an adversary who **records ciphertext today and waits for the cryptography itself to fall**. HNDL is the one comms threat where the adversary needs no access at all — just storage — which makes it an Archetype 6/7 (institutional, nation-state) capability by default, and the reason "we'll migrate when quantum computers exist" is a category error: the exposure window opened when the recording started.

**Design rules:**
- **Hybrid, never pure-PQ:** every current production deployment pairs ML-KEM with a classical exchange (X25519) — a break in either alone changes nothing. Match that posture; PQ algorithms are young.
- **Confidentiality first, signatures later:** HNDL threatens *recorded content*; authentication is verified live, so a future quantum break of today's Ed25519 signature doesn't retroactively forge yesterday's handshake. Migrate KEMs before signatures.
- **Deployment state (verified 2026-07):** Signal — PQXDH (2023) + SPQR/Triple Ratchet (2025), full hybrid stack · Apple iMessage — PQ3 (2024), hybrid with ongoing PQ rekeying · TLS — hybrid X25519+ML-KEM key shares now common at major edges · **MLS (RFC 9420, 2023)** — the IETF standard for *group* E2EE (TreeKEM continuous group key agreement, scales to large groups where pairwise Signal sessions don't); PQ ciphersuites in IETF draft. For new group-messaging designs, MLS is the default answer; for new pairwise designs, PQXDH+SPQR semantics.
- **Longevity test:** if the content must stay confidential for 10+ years (health records, legal files, source protection — exactly this suite's clientele), hybrid PQ is a *current* requirement, not a roadmap item. Pair with the mixnet layer above: HNDL applies to metadata archives too, and no KEM migration fixes recorded traffic *patterns* — only cover traffic and mixing do.

## References

- Chaum, D. (1981). "Untraceable electronic mail, return addresses, and digital pseudonyms." *Communications of the ACM 24(2).*
- Chaum, D. (1985). "Security without identification." *Communications of the ACM 28(10).*
- Chaum, D. (1988). "The dining cryptographers problem: Unconditional sender and recipient untraceability." *Journal of Cryptology 1(1).*
- Rivest, R. (1998). "Chaffing and winnowing: Confidentiality without encryption." *people.csail.mit.edu/rivest/pubs/Riv98a.prepub.txt.*
- Danezis, G. (2003). "Statistical disclosure attacks: Traffic confirmation in open environments." *IFIP SEC 2003.*
- Borisov, N., Goldberg, I. & Brewer, E. (2004). "Off-the-record communication, or, why not to use PGP." *WPES 2004.*
- Dingledine, R. & Mathewson, N. (2006). "Anonymity loves company: Usability and the network effect." *WEIS 2006.*
- Pfitzmann, A. & Hansen, M. (2010). "A terminology for talking about privacy by data minimization." *v0.34.*
- Houmansadr, A., Brubaker, C. & Shmatikov, V. (2013). "The parrot is dead: Observing unobservable network communications." *IEEE S&P 2013.*
- Franck, C. & van de Graaf, J. (2014). "Dining cryptographers are practical." *arXiv:1402.2269.*
- Melara, M., et al. (2015). "CONIKS: Bringing key transparency to end users." *USENIX Security 2015.*
- Nikitin, K., et al. (2019). "Reducing metadata leakage from encrypted files and communication with PURBs." *arXiv:1806.03160v4.*
- Abelson, H., et al. (2021). "Bugs in our pockets: The risks of client-side scanning." *arXiv:2110.07450; Journal of Cybersecurity 10(1), 2024.*
- Goldberg, I. (2000). "Privacy-enhancing technologies for the Internet." *PhD Thesis, UC Berkeley.*
- Marlinspike, M. & Perrin, T. (2016). "The Double Ratchet algorithm." *signal.org/docs/specifications/doubleratchet.*
- Marlinspike, M. & Perrin, T. (2016). "The X3DH key agreement protocol." *signal.org/docs/specifications/x3dh.*
- Dingledine, R., Mathewson, N. & Syverson, P. (2004). "Tor: The second-generation onion router." *USENIX Security 2004.*
- Piotrowska, A., et al. (2017). "The Loopix anonymity system." *USENIX Security 2017.*
- Farrell, S. & Tschofenig, H. (2014). "Pervasive Monitoring Is an Attack." *RFC 7258 / BCP 188, IETF.*
- Kret, E. & Schmidt, R. (2023). "The PQXDH key agreement protocol." *signal.org/docs/specifications/pqxdh.*
- Signal (2025). "Signal Protocol and post-quantum ratchets (SPQR)." *signal.org/blog/spqr.*
- Barnes, R., et al. (2023). "The Messaging Layer Security (MLS) protocol." *RFC 9420, IETF.*
- Bhargavan, K., et al. (2024). "Formal verification of the PQXDH post-quantum key agreement protocol." *USENIX Security 2024.*

---

## Noise Protocol Framework

**Specification:** Trevor Perrin, "The Noise Protocol Framework" (2018). *noiseprotocol.org/noise.html*

A framework for building cryptographic protocols from composable patterns. Underlies WireGuard, the Signal Protocol's transport layer (Noise_XX), and is increasingly used for IoT and embedded systems.

### Why Noise for constrained / low-bandwidth channels

A common pattern for a constrained channel is a static AES-256-GCM key with a durable nonce pool: confidentiality and replay prevention, but no forward secrecy — if the static key is compromised, all past traffic is decryptable. An ad-hoc ephemeral X25519 handshake is the usual first fix.

The Noise Protocol Framework provides the correctly-specified, battle-hardened version of that fix. A Noise handshake fits into 1-3 short frames (32-96 bytes depending on pattern) and provides mutual authentication, forward secrecy, and break-in recovery — well suited to low-bandwidth or embedded transports.

### Noise Handshake Patterns

Patterns are named by the keys used. Each character represents a message:

```
XX pattern (mutual authentication, both parties unknown):
  → e              (initiator sends ephemeral key)
  ← e, ee, s, es   (responder sends ephemeral + static, mixes DHs)
  → s, se           (initiator sends static, mixes DH)
  [Transport phase: both parties have authenticated session key]
```

**Example — a constrained transport:**

```
Recommended: Noise_XX_25519_AESGCM_SHA256

Rationale:
  - XX: mutual authentication (sender and receiver authenticate each other)
  - 25519: X25519 for all DH operations
  - AESGCM: transport encryption (compatible with existing AES-256-GCM layer)
  - SHA256: hash function

Handshake size: 3 messages
  Message 1: 32 bytes (initiator ephemeral key)
  Message 2: 96 bytes (responder ephemeral + static + auth tag)
  Message 3: 64 bytes (initiator static + auth tag)
  Total: 192 bytes — small enough for constrained / low-bandwidth transports

Post-handshake: transport keys derived; AES-256-GCM for all subsequent frames
Forward secrecy: yes — ephemeral keys deleted after handshake
Break-in recovery: yes — new handshake restores security after compromise
```

**NNpsk0 pattern (pre-shared key, simpler):**
```
NNpsk0:
  → psk, e         (initiator sends ephemeral, applies PSK)
  ← e, ee           (responder sends ephemeral, completes DH)
  [Transport phase]

Use when: both parties share a pre-distributed key (a pre-shared-key / one-way delivery mode).
Simpler than XX; does not provide mutual authentication.
Size: 2 messages, ~64 bytes total — fits in a single short frame.
```

### Noise vs. Ad-hoc X25519

| Property | Ad-hoc X25519 | Noise_XX |
|---|---|---|
| Forward secrecy | Yes | Yes |
| Mutual authentication | No | Yes |
| Break-in recovery | No | Yes |
| Protocol specification | Custom | Public and versioned (noiseprotocol.org); not an IETF standard |
| Implementation | Custom code | libnoise-c, snow (Rust), noise-protocol (Go) |
| Handshake overhead | ~64 bytes | ~192 bytes |
| Auditability | Low | High |

**Recommendation:** Noise_XX for standard session mode (mutual authentication); Noise_NNpsk0 for a pre-shared-key / anonymous-sender mode.

### Libraries

- `snow` (Rust) — Noise protocol; production-grade; no_std support for embedded
- `noise-protocol` (Go) — Full Noise framework
- `libnoise-c` (C) — Reference C implementation
- `noise-java` (Java/Android)

### Noise for agent / fleet communications

For inter-agent communication in a multi-agent fleet, Noise_IK (initiator knows responder's static key) provides efficient authenticated sessions:

```
IK pattern:
  → e, es, s, ss    (single round-trip — initiator knows responder static key)
  ← e, ee, se       (responder completes)

Advantage: 1 round-trip vs. 2 for XX.
Use case: agents with known, pre-registered identities (fleet members).
```

This gives each agent a verifiable, stable identity (static key registered at fleet initialization) while providing per-session forward secrecy.

### References

- Perrin, T. (2018). "The Noise Protocol Framework, Revision 34." *noiseprotocol.org.*
- Donenfeld, J. (2017). "WireGuard: Next generation kernel network tunnel." *NDSS 2017.* (Noise_IKpsk2 deployment)
- Marlinspike, M. (2016). "Signal Protocol." Uses Noise as transport layer.
