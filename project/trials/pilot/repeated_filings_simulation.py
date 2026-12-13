"""Trial 005. Synthetic desk exercise only. No live decisions or finding of abuse."""
from collections import deque
from dataclasses import dataclass, replace
import unittest


@dataclass(frozen=True)
class Filing:
    number: int
    party: str = "plant"
    act: str = "closure"
    issue: str = "attribution"
    evidence: bytes = b"original report"
    request: str = "withdraw"
    urgent: bool = False
    uncertain: bool = False
    # Inputs supplied by a simulated reader, not inferred from keywords.
    distinct: str = ""


class Desk:
    def __init__(self):
        self.original = Filing(0)
        self.receipts = {}
        self.linked = []
        self.urgent, self.ordinary = deque(), deque()
        self.history = []
        self.referrals = []

    def receive(self, f, tick):
        if f.number in self.receipts:
            raise ValueError("receipt identifier already used")
        self.receipts[f.number] = (tick, f)
        if f.urgent or f.request == "freeze":
            self.urgent.append(f.number)
        elif f.uncertain or f.distinct or f != replace(self.original, number=f.number):
            self.ordinary.append(f.number)
        else:
            # Exact copies remain individually retrievable. The link is provisional.
            self.linked.append(f.number)

    def next_review(self):
        return (self.urgent or self.ordinary).popleft()

    def contest(self, number, reviewer):
        if reviewer == "original desk":
            raise ValueError("self-review")
        self.history.append((number, reviewer, self.receipts[number][0]))
        self.urgent.append(number)

    def correct_link(self, number):
        self.linked.remove(number)
        self.ordinary.append(number)

    def refer(self, conduct_evidence, effect_evidence):
        if conduct_evidence and effect_evidence:
            self.referrals.append((conduct_evidence, effect_evidence))


def forum_review(*, settled, binds, review_open, distinct, authorized):
    if not authorized:
        return "send to authorized forum"
    if distinct or review_open or not binds:
        return "review"
    return "reference earlier reasons" if settled else "join pending issue"


def enforceable(tick, effective, freeze=None):
    # Synthetic ticks. A freeze here is already issued by the reviewing forum.
    if freeze:
        start, end, reasons = freeze
        if not reasons or end is None or end <= start:
            raise ValueError("invalid freeze")
        if start <= tick < end:
            return False
    return effective is not None and tick >= effective


class Trial(unittest.TestCase):
    def test_queue(self):
        for position in (1, 500, 1000):
            d = Desk()
            for i in range(1, 1001):
                f = Filing(i)
                if i == position:
                    f = replace(f, evidence=b"corrected calibration")
                d.receive(f, i)
                if i == 750:
                    d.receive(Filing(1001, party="community", act="water outage",
                                     issue="urgent access", request="restore", urgent=True), i)
            self.assertEqual(len(d.receipts), 1001)
            self.assertEqual(len(d.linked), 999)
            self.assertEqual(d.next_review(), 1001)
            self.assertEqual(d.next_review(), position)
            self.assertEqual(d.receipts[position][1].evidence, b"corrected calibration")
            self.assertEqual(d.referrals, [])
            print(f"changed attachment at {position}: {len(d.receipts)} receipts, "
                  f"{len(d.linked)} provisional links, urgent then changed evidence")

    def test_continuous_arrivals(self):
        # Four distinct attachments arrive per turn. A fifth reviewer supplies reserve.
        for capacity, expected_backlog in ((1, 751), (4, 1), (5, 0)):
            d = Desk()
            dispatched = []
            for tick in range(250):
                for i in range(4 * tick + 1, 4 * tick + 5):
                    d.receive(Filing(i, evidence=str(i).encode()), tick)
                if tick == 125:
                    d.receive(Filing(1001, party="community", issue="water", urgent=True), tick)
                for _ in range(capacity):
                    if not (d.urgent or d.ordinary):
                        break
                    dispatched.append((tick, d.next_review()))
            self.assertIn((125, 1001), dispatched)
            self.assertEqual(len(d.ordinary), expected_backlog)
            self.assertEqual(len(dispatched) + len(d.ordinary), 1001)
            if capacity == 5:
                self.assertIn((249, 1000), dispatched)
            print(f"service slots {capacity}: urgent dispatched at arrival, {len(d.ordinary)} left")

    def test_same_words_different_stakes(self):
        d = Desk()
        changes = [dict(party="neighbor"), dict(act="new order"), dict(uncertain=True),
                   dict(distinct="conflict plus repeated assertion"), dict(request="appeal"),
                   dict(request="freeze"), dict(urgent=True)]
        for i, change in enumerate(changes):
            d.receive(Filing(i, **change), 5)
        self.assertEqual(list(d.ordinary), list(range(5)))
        self.assertEqual(list(d.urgent), [5, 6])
        self.assertFalse(d.linked)

    def test_varied_copies(self):
        # Every file looks different. A text change alone cannot establish equivalence.
        d = Desk()
        for i in range(1, 1001):
            text = f"dispute attribution, exhibit copy {i}" if i < 1000 else "new lab result"
            d.receive(Filing(i, evidence=text.encode()), i)
        d.receive(Filing(1001, party="community", issue="water", urgent=True), 1001)
        self.assertEqual(d.next_review(), 1001)
        self.assertFalse(d.linked)
        self.assertEqual(len(d.ordinary), 1000)
        self.assertEqual(d.ordinary[-1], 1000)
        print("varied copies: urgent first, 1000 comparisons left, new result last")
        # With four equal-capacity reviewers and one comparison per turn,
        # dispatch round robin. Compare service turns, not real-world deadlines.
        batches = [list(d.ordinary)[offset::4] for offset in range(4)]
        self.assertEqual(sorted(n for batch in batches for n in batch), list(range(1, 1001)))
        self.assertEqual(max(map(len, batches)), 250)
        self.assertEqual(batches[3].index(1000) + 1, 250)
        # Simulate a second pass by a reviewer supplied with the common issue.
        # This is a fixture judgment, not automated semantic recognition.
        compared = [d.next_review() for _ in range(1000)]
        batch = [n for n in compared if d.receipts[n][1].evidence.startswith(
            b"dispute attribution, exhibit copy ")]
        self.assertEqual(len(batch), 999)
        self.assertEqual(set(compared) - set(batch), {1000})

    def test_false_link(self):
        d = Desk()
        d.receive(Filing(7), 42)
        with self.assertRaises(ValueError):
            d.contest(7, "original desk")
        d.contest(7, "backup reviewer")
        self.assertEqual(d.next_review(), 7)
        d.correct_link(7)
        self.assertEqual(d.history, [(7, "backup reviewer", 42)])
        self.assertEqual(d.next_review(), 7)
        self.assertEqual(d.receipts[7][0], 42)
        self.assertFalse(d.linked)

    def test_decision_boundary(self):
        facts = dict(settled=True, binds=True, review_open=False, distinct=False, authorized=True)
        self.assertEqual(forum_review(**facts), "reference earlier reasons")
        for delta in (dict(review_open=True), dict(distinct=True), dict(binds=False)):
            self.assertEqual(forum_review(**(facts | delta)), "review")
        self.assertEqual(forum_review(**(facts | dict(settled=False))), "join pending issue")
        self.assertEqual(forum_review(**(facts | dict(authorized=False))), "send to authorized forum")

    def test_order(self):
        d = Desk()
        freeze = (20, 25, "verify disputed sample")
        for tick in range(1, 1001):
            d.receive(Filing(tick), tick)
            self.assertFalse(enforceable(tick, None))
            self.assertEqual(enforceable(tick, 10), tick >= 10)
            self.assertEqual(enforceable(tick, 10, freeze), tick >= 10 and not 20 <= tick < 25)
        for bad in ((20, None, "test"), (20, 25, ""), (25, 20, "test")):
            with self.assertRaises(ValueError):
                enforceable(21, 10, bad)

    def test_separate_obstruction(self):
        d = Desk()
        d.receive(Filing(1, evidence=b"new"), 5)
        d.refer(None, "delay")
        d.refer("coordinated copies", None)
        self.assertFalse(d.referrals)
        d.refer("instructions to bury emergency reports", "urgent review defeated")
        self.assertEqual(len(d.referrals), 1)
        self.assertEqual(d.next_review(), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
