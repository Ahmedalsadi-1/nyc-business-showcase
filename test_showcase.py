from unittest import TestCase
from unittest.mock import patch, call
import showcase


class TestCatalog(TestCase):
    def test_inventory(self):
        items = dict(showcase.catalog(showcase.ROOT))
        self.assertEqual(len(items), 125)
        self.assertTrue(all(k.is_file() for k in items.values()))

    @patch("showcase.subprocess.run")
    def test_pair(self, run):
        slug = "170th-auto-mechanic"
        self.assertEqual(showcase.main(argv=["170th auto mechanic", "--open"]), 0)
        kit = str(showcase.ROOT / "pitch-kits" / (slug + ".md"))
        self.assertEqual(run.call_args_list, [
            call(["wsh", "web", "open", showcase.BASE + slug + "/"], check=True, timeout=15),
            call(["wsh", "view", kit], check=True, timeout=15)])

    @patch("showcase.subprocess.run")
    def test_no_open(self, run):
        self.assertEqual(showcase.main(argv=["170th"]), 0)
        self.assertEqual(showcase.main(argv=["../", "--open"]), 1)
        with self.assertRaises(SystemExit):
            showcase.main(argv=["auto", "--open"])
        run.assert_not_called()
