import unittest

from check import check, check_anchor


class PortfolioTests(unittest.TestCase):
    def test_html_project_cards(self):
        card = '<a href="https://github.com/Pushpraj5732/robo"><img src="./art/smash.svg" alt="EKAGRATA"></a>'
        self.assertIn('/repos/Pushpraj5732/robo', check(self.projects + card))

    def test_require_accessible_art(self):
        with self.assertRaises(ValueError):
            check(self.projects + '<img src="./art/map.svg">')

    def test_missing_art(self):
        with self.assertRaises(FileNotFoundError):
            check(self.projects + '<img src="./art/missing.svg" alt="Missing">')

    root = 'https://github.com/Pushpraj5732/'
    projects = ' '.join(f'[project](https://github.com/Pushpraj5732/{n})' for n in ('one','two','three'))

    def test_keep_anchor_when_project_is_also_linked(self):
        paths = check(self.projects + f' [demo]({self.root}one#demo)')
        self.assertIn('/repos/Pushpraj5732/one/readme#demo', paths)
        self.assertEqual(len(paths), 4)

    def test_rendered_heading_ids(self):
        for value in ('demo', 'user-content-demo'):
            check_anchor(f'<a id="{value}"></a>', 'demo')

    def test_link_text_and_longer_heading_do_not_count(self):
        with self.assertRaises(ValueError):
            check_anchor('<a href="#demo">demo</a><h2 id="demo-2">Demo</h2>', 'demo')

    def test_badge_and_workflow_share_one_check(self):
        url = self.root + 'one/actions/workflows/ci.yml'
        self.assertEqual(len(check(self.projects + f' [![CI]({url}/badge.svg)]({url})')), 4)

    def test_typo_in_badge_path(self):
        with self.assertRaises(ValueError):
            check(self.projects + f' ![CI]({self.root}one/actions/workflows/ci.yml/badges.svg)')

    def test_project_count_requires_distinct_projects(self):
        with self.assertRaises(ValueError):
            check(f'[one]({self.root}one)' * 3)
