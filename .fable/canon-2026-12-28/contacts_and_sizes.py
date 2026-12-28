"""The numbers of our own in skills/privacy-architecture/references/comms.md. contacts_and_sizes.py (needs numpy). Log: contacts_and_sizes.log.
1. Statistical disclosure (Danezis 2003, equation 6): rounds in which Alice sends one message until her contacts stand out, checked by
   simulation: everyone else picks recipients evenly, Alice picks evenly among her contacts, and the attacker only counts.
2. Padme (Nikitin et al. 2019): most and mean padding, and how many different sizes are left."""
import numpy as np

def rounds(batch, users, contacts, sure):
    return (sure * (np.sqrt(contacts - 1) + contacts / users * np.sqrt((users - 1) * (batch - 1)))) ** 2

def found(batch, users, contacts, t, rng, runs=300):
    share = complete = 0
    for _ in range(runs):
        seen = rng.multinomial((batch - 1) * t, np.full(users, 1 / users)); seen[:contacts] += rng.multinomial(t, np.full(contacts, 1 / contacts))
        top = np.argsort(seen + rng.random(users) * 1e-6)[-contacts:]; hit = (top < contacts).sum(); share += hit / contacts; complete += hit == contacts
    return share / runs, complete / runs

def padme(n):
    if n < 2: return n
    e = n.bit_length() - 1; low = e - e.bit_length(); mask = (1 << low) - 1
    return (n + mask) & ~mask

if __name__ == "__main__":
    rng = np.random.default_rng(1); print("batch  users contacts | rounds: share of the contacts found, chance of the full list")
    for batch, users, contacts in ((10, 1000, 5), (100, 1000, 5), (100, 1000, 20), (1000, 10000, 5), (1000, 100000, 20)):
        need = [int(np.ceil(rounds(batch, users, contacts, s))) for s in (2, 3)]
        cells = [f"{t}: {a:.0%}, {b:.0%}" for t in (1, *need, 2 * need[1]) for a, b in [found(batch, users, contacts, t, rng)]]
        print(f"{batch:5} {users:6} {contacts:8} | " + " | ".join(cells))
    for low, high in ((1, 100), (100, 1000), (1000, 100_000), (100_000, 2_000_000)):
        sizes = range(low, high); extra = [padme(n) / n - 1 for n in sizes]; worst = max(sizes, key=lambda n: padme(n) / n)
        print(f"padme {low} to {high} bytes: most {max(extra):.2%} (at {worst}), mean {np.mean(extra):.2%}, {len(sizes)} sizes become {len({padme(n) for n in sizes})}")
