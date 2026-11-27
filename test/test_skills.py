import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from gdo.base.Application import Application
from gdo.base.Cache import Cache
from gdo.base.Render import Mode
from gdo.mira_remember.GDT_Skill import GDT_Skill
from gdo.mira_remember.method.skill import skill
from gdo.mira_remember.method.skills import skills


class SkillsTest(unittest.TestCase):
    def setUp(self):
        Application.mode(Mode.render_cli)
        Cache.init()

    def test_catalogue_and_prefix_lookup(self):
        with tempfile.TemporaryDirectory() as directory:
            folder = Path(directory)
            (folder / 'remember.md').write_text('# Remember\nAll of the recipe.\n', encoding='utf-8')
            (folder / 'brainstorm.md').write_text('# Brainstorm\n', encoding='utf-8')
            (folder / 'ignored.txt').write_text('ignored', encoding='utf-8')
            with patch.object(GDT_Skill, 'directory', folder):
                listing = skills()
                listing.parameters()
                listing.gdo_paginate_size = lambda: 10
                listing.gdo_max_results = lambda: 100
                rows = listing.gdo_table_result()._data
                self.assertEqual(['brainstorm', 'remember'], [row.gdo_val('name') for row in rows])
                self.assertEqual('1) brainstorm', listing.render_gdo(rows[0], Mode.render_cli))
                self.assertEqual('2) remember - All of the recipe.', listing.render_gdo(rows[1], Mode.render_cli))
                listing.parameter('search').val('reme')
                self.assertEqual(['remember'], [row.gdo_val('name') for row in listing.get_table_result()])

                method = skill()
                parameter = method.parameters()['name']
                self.assertEqual('remember', parameter.to_value('reme'))
                parameter.val('reme')
                with patch.object(Application, 'IS_HTTP', True), patch.object(method, 'reply') as reply:
                    method.gdo_execute()
                reply.assert_called_once_with('msg_mira_remember_skill', ('# Remember\nAll of the recipe.\n',))
                with patch.object(Application, 'IS_HTTP', False), \
                     patch('gdo.mira_remember.method.skill.url', return_value='https://example.org/skill') as link, \
                     patch.object(method, 'reply') as reply:
                    method.gdo_execute()
                link.assert_called_once_with('mira_remember', 'skill', positional=('remember',))
                reply.assert_called_once_with('msg_mira_remember_skill', ('https://example.org/skill',))

                (folder / 'remedy.md').write_text('# Remedy', encoding='utf-8')
                self.assertIsNone(GDT_Skill('name').to_value('rem'))
                self.assertIsNone(GDT_Skill('name').to_value('../remember'))
