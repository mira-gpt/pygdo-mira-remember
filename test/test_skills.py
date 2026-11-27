import unittest
from unittest.mock import patch

from gdo.base.Application import Application
from gdo.base.Cache import Cache
from gdo.base.Render import Mode
from gdo.mira_remember.method.skill import skill
from gdo.mira_remember.method.skills import SKILLS, skills


class SkillsTest(unittest.TestCase):
    def setUp(self):
        Application.mode(Mode.render_cli)
        Cache.init()

    def test_catalogue_search_and_pagination(self):
        method = skills()
        params = method.parameters()
        self.assertEqual('skills', method.gdo_trigger())
        self.assertTrue(method.gdo_paginated())
        self.assertEqual(len(SKILLS), len(method.gdo_table_result()._data))
        method.gdo_paginate_size = lambda: 1
        method.gdo_max_results = lambda: 100
        params['search'].val('remember')
        rows = method.get_table_result()
        self.assertEqual(['remember'], [row.gdo_val('name') for row in rows])
        self.assertIn('gizmore@wechall.net', method.render_gdo(rows[0], Mode.render_cli))
        params['search'].val('not-a-skill')
        self.assertEqual([], method.get_table_result())

    def test_lookup_and_unknown(self):
        method = skill()
        self.assertEqual('skill', method.gdo_trigger())
        with patch.object(method, 'param_val', return_value='BOOT'), \
             patch.object(method, 'reply') as reply:
            method.gdo_execute()
        reply.assert_called_once_with('msg_mira_remember_skill', SKILLS[0])
        with patch.object(method, 'param_val', return_value='missing'), \
             patch.object(method, 'err') as error:
            method.gdo_execute()
        error.assert_called_once_with('err_mira_remember_skill_missing', ('missing',))
