"""Headless tests for asciifarm: no terminal needed.

    python3 -m unittest discover tests
"""
import importlib.machinery
import importlib.util
import os
import random
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "..", "asciifarm")
loader = importlib.machinery.SourceFileLoader("asciifarm", PATH)
spec = importlib.util.spec_from_loader("asciifarm", loader)
af = importlib.util.module_from_spec(spec)
loader.exec_module(af)

VALID_MASK = set("krgybmcwKRGYBMCW ")


def art_pairs():
    """(name, art, mask) for every piece of art that has a mask."""
    for name, value in vars(af).items():
        if not name.endswith("_MASK"):
            continue
        art = getattr(af, name[:-5])
        if isinstance(value, list):
            for i, (a, m) in enumerate(zip(art, value)):
                yield "%s[%d]" % (name[:-5], i), a, m
        else:
            yield name[:-5], art, value


class ArtTest(unittest.TestCase):
    def test_masks_line_up_with_art(self):
        for name, art, mask in art_pairs():
            arows, mrows = af.lines_of(art), af.lines_of(mask)
            self.assertLessEqual(len(mrows), len(arows), name)
            for y, (a, m) in enumerate(zip(arows, mrows)):
                where = "%s row %d" % (name, y)
                self.assertLessEqual(len(m.rstrip()), len(a), where)
                left, right = len(a) - len(a.lstrip()), len(a.rstrip())
                for x, ch in enumerate(m):
                    self.assertIn(ch, VALID_MASK, where)
                    if ch != " ":
                        self.assertTrue(left <= x < right, "%s colours "
                                        "outside the art at column %d"
                                        % (where, x))

    def test_mask_lists_match_frame_counts(self):
        for name, value in vars(af).items():
            if name.endswith("_MASK") and isinstance(value, list):
                self.assertEqual(len(value), len(getattr(af, name[:-5])),
                                 name)

    def test_frames_of_a_sprite_share_a_size(self):
        for name, sp in af.build_species().items():
            if isinstance(sp, dict):
                right, left = sp["walk"]
                sizes = {(f.width, f.height) for f in right + left}
                self.assertEqual(len(sizes), 1, "%s: %s" % (name, sizes))

    def test_everything_fits_a_small_terminal(self):
        for name, sp in af.build_species().items():
            if isinstance(sp, dict):
                f = sp["walk"][0][0]
                self.assertLessEqual(f.width, 60, name)
                self.assertLessEqual(f.height, 10, name)

    def test_mirror_twice_is_identity(self):
        for art in af.COW + af.PIG + af.TRACTOR + [af.BARN, af.SUN]:
            rows = [r.rstrip() for r in af.lines_of(art)]
            twice = af.mirror(af.mirror(art))
            self.assertEqual([r.rstrip() for r in af.lines_of(twice)], rows)

    def test_mirror_flips_direction(self):
        self.assertEqual(af.mirror("(o>"), "<o)")
        self.assertEqual(af.mirror("/_\\"), "/_\\")
        self.assertEqual(af.mirror(" ab\nabc"), "ba \ncba")

    def test_paint_follows_the_art_when_flipped(self):
        right = af.Frame("(o>", "w", paint={">": "Y"})
        left = af.Frame("(o>", "w", paint={">": "Y"}, flip=True)
        self.assertEqual(sorted(right.cells),
                         [(0, 0, "(", "w"), (1, 0, "o", "w"), (2, 0, ">", "Y")])
        self.assertEqual(sorted(left.cells),
                         [(0, 0, "<", "Y"), (1, 0, "o", "w"), (2, 0, ")", "w")])


class FarmTest(unittest.TestCase):
    def run_farm(self, farm, seconds):
        for _ in range(int(af.FPS * seconds)):
            farm.update(1.0 / af.FPS)
            yield

    def test_runs_at_many_sizes(self):
        for w, h in [(1, 1), (10, 5), (20, 8), (40, 12), (80, 24),
                     (132, 43), (220, 60)]:
            rows = af.snapshot(w, h, seconds=30, seed=w * h).split("\n")
            self.assertEqual(len(rows), h, (w, h))
            self.assertTrue(all(len(r) <= w for r in rows), (w, h))

    def test_every_event_crosses_the_screen(self):
        farm = af.Farm(100, 30)
        for event in farm.ground_events() + farm.sky_events():
            for seed in (0, 1):
                random.seed(seed)
                sprite = event()
                for _ in self.run_farm(farm, 120):
                    if not sprite.alive:
                        break
                self.assertFalse(sprite.alive, event.__name__)

    def test_population_is_kept_up(self):
        random.seed(5)
        farm = af.Farm(80, 24)
        for _ in self.run_farm(farm, 180):
            pass
        walkers = [s for s in farm.sprites if isinstance(s, af.Walker)]
        self.assertGreater(len(walkers), 0)
        self.assertLess(len(farm.sprites), 200)

    def test_animals_stay_in_the_field(self):
        random.seed(9)
        farm = af.Farm(90, 30)
        for _ in self.run_farm(farm, 60):
            for s in farm.sprites:
                if isinstance(s, af.Walker):
                    self.assertGreaterEqual(s.y, farm.field_top - 1)
                    self.assertLess(s.y + s.height, farm.height)

    def test_chicks_follow_behind_the_hen(self):
        farm = af.Farm(80, 24)
        walk = farm.species["chicken"]["walk"]
        for speed in (3, -3):
            hen = af.Walker(*walk, 30, 12, 100, speed)
            farm.add_chicks(hen)
            for chick in hen.followers:
                if speed > 0:
                    self.assertLess(chick.x, hen.x)
                else:
                    self.assertGreater(chick.x, hen.x + hen.width)

    def test_changing_pose_keeps_the_feet_and_rear_in_place(self):
        farm = af.Farm(120, 40)
        cow = farm.species["cow"]
        for speed in (2, -2):
            a = af.Walker(*cow["walk"], 50, 20, 100, speed, idle=cow["idle"])
            feet, rear = a.y + a.height, (a.x if speed > 0 else a.x + a.width)
            a.rest(10, farm)
            self.assertNotEqual(a.frames, a.walk[0 if speed > 0 else 1])
            for _ in range(3):
                self.assertEqual(a.y + a.height, feet)
                self.assertEqual(a.x if speed > 0 else a.x + a.width, rear)
                a.update(1.0, farm)


if __name__ == "__main__":
    unittest.main()
