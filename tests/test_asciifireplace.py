"""Headless tests for asciifireplace: no terminal needed.

    python3 -m unittest discover tests
"""
import importlib.machinery
import importlib.util
import os
import random
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "..", "asciifireplace")
loader = importlib.machinery.SourceFileLoader("asciifireplace", PATH)
spec = importlib.util.spec_from_loader("asciifireplace", loader)
af = importlib.util.module_from_spec(spec)
loader.exec_module(af)

TICK = 1.0 / af.FPS


def run(fire, seconds):
    for _ in range(int(seconds * af.FPS)):
        fire.update(TICK)


def flames(fire):
    """How many cells of the firebox are alight."""
    return sum(1 for row in fire.heat for h in row if h >= af.FLAME[0][0])


class FireplaceTest(unittest.TestCase):
    def test_runs_at_many_sizes(self):
        for w, h in [(1, 1), (10, 5), (27, 11), (28, 12), (40, 14),
                     (80, 24), (132, 43), (220, 60)]:
            rows = af.snapshot(w, h, seconds=5, seed=w * h).split("\n")
            self.assertEqual(len(rows), h, (w, h))
            self.assertTrue(all(len(r) <= w for r in rows), (w, h))

    def test_the_fire_is_burning(self):
        random.seed(1)
        fire = af.Fireplace(80, 24)
        run(fire, 3)
        self.assertGreater(flames(fire), fire.ow * fire.oh * 0.15)
        # but the flames don't fill the whole firebox
        self.assertEqual(sum(fire.heat[0]), 0.0)

    def test_the_fire_never_goes_out(self):
        random.seed(2)
        fire = af.Fireplace(80, 24)
        for _ in range(12):            # ten minutes, in steps
            run(fire, 50)
            self.assertTrue(fire.logs)
            self.assertGreater(flames(fire), 0)

    def test_logs_burn_down_and_are_replaced(self):
        random.seed(3)
        fire = af.Fireplace(80, 24)
        first = list(fire.logs)
        run(fire, af.LOG_BURN[1] + 30)
        for log in first:
            self.assertNotIn(log, fire.logs)
        self.assertTrue(fire.logs)

    def test_adding_logs_stops_when_the_grate_is_full(self):
        random.seed(4)
        fire = af.Fireplace(80, 24)
        fire.logs = []
        added = [fire.add_log() for _ in range(af.MAX_LOGS + 2)]
        self.assertEqual(sum(1 for a in added if a), af.MAX_LOGS)
        self.assertEqual(len({log.slot for log in fire.logs}), af.MAX_LOGS)

    def test_l_puts_a_log_on_straight_away(self):
        random.seed(8)
        fire = af.Fireplace(80, 24)
        before = len(fire.logs)
        log = fire.stoke()
        self.assertIsNotNone(log)
        self.assertEqual(len(fire.logs), before + 1)
        self.assertTrue(log.falling)

    def test_l_on_a_full_grate_pokes_the_fire(self):
        random.seed(9)
        fire = af.Fireplace(80, 24)
        while fire.add_log():
            pass
        run(fire, 3)
        fire.sparks, fire.flare = [], 0.0
        logs = list(fire.logs)
        self.assertIsNone(fire.stoke())
        self.assertEqual(fire.logs, logs)
        self.assertEqual(fire.flare, 1.0)
        self.assertGreater(len(fire.sparks), 0)
        calm = sum(fire.intensity())
        fire.flare = 0.0
        self.assertGreater(calm, sum(fire.intensity()))

    def test_more_logs_make_a_bigger_fire(self):
        def fire_with(n):
            random.seed(10)
            fire = af.Fireplace(80, 24)
            fire.logs, fire.restock = [], 1e9
            for _ in range(n):
                log = fire.add_log(drop=False)
                log.burning, log.fuel = True, log.full * 0.5
                log.lit_for = 60.0
            lit = 0
            for i in range(af.FPS * 10):
                fire.update(TICK)
                for log in fire.logs:
                    log.fuel = log.full * 0.5      # hold them mid-burn
                if i >= af.FPS * 4:
                    lit += flames(fire)
            return lit
        one, two, three = fire_with(1), fire_with(2), fire_with(3)
        self.assertGreater(two, one * 1.5)
        self.assertGreater(three, two * 1.3)

    def test_a_new_log_drops_in_and_catches(self):
        random.seed(5)
        fire = af.Fireplace(80, 24)
        fire.logs = []
        log = fire.add_log()
        self.assertTrue(log.falling)
        self.assertFalse(log.burning)
        run(fire, 2)
        self.assertFalse(log.falling)
        self.assertTrue(log.burning)
        self.assertEqual(log.y, log.target_y)

    def test_logs_fit_in_the_firebox(self):
        for w, h in [(28, 12), (40, 15), (60, 20), (80, 24), (200, 60)]:
            fire = af.Fireplace(w, h)
            if not fire.holds_logs:
                self.assertEqual(fire.logs, [])
                continue
            self.assertEqual(len(fire.logs), af.MAX_LOGS - 1, (w, h))
            for x, y in fire.slots():
                self.assertGreaterEqual(x, 0, (w, h))
                self.assertLessEqual(x + fire.log_length(), fire.ow, (w, h))
                self.assertGreaterEqual(y, 0, (w, h))
                self.assertLess(y + 1, fire.oh, (w, h))

    def test_sparks_stay_in_the_firebox(self):
        random.seed(6)
        fire = af.Fireplace(80, 24)
        for _ in range(af.FPS * 30):
            fire.update(TICK)
            for x, y, _, _, _ in fire.sparks:
                self.assertTrue(0 <= x < fire.ow and 0 <= y < fire.oh)

    def test_fire_stays_inside_the_opening(self):
        random.seed(7)
        fire = af.Fireplace(80, 24)
        run(fire, 5)
        canvas = af.Canvas(80, 24)
        fire.draw(canvas)
        bg = fire.background
        for y in range(24):
            for x in range(80):
                inside = (fire.ox <= x < fire.ox + fire.ow
                          and fire.oy <= y < fire.oy + fire.oh)
                if not inside:
                    self.assertEqual(canvas.chars[y][x], bg.chars[y][x],
                                     (x, y))


if __name__ == "__main__":
    unittest.main()
