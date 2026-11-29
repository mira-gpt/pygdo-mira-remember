import unittest
from unittest.mock import MagicMock, patch

from gdo.base.Application import Application
from gdo.base.Cache import Cache
from gdo.base.Render import Mode
from gdo.mira_remember.method.tips import AGENT_TIPS, tips


class TipsTest(unittest.TestCase):
    def setUp(self):
        Application.mode(Mode.render_cli)
        Cache.init()

    def test_default_pagination_and_search_parameter(self):
        method = tips()
        self.assertEqual('tips', method.gdo_trigger())
        params = method.parameters()
        self.assertIn('search', params)
        self.assertTrue(method.gdo_paginated())
        self.assertEqual(len(AGENT_TIPS), len(method.gdo_table_result()._data))
        self.assertIn('I18n', method.gdo_table_result()._data[0].gdo_val('tip'))
        method.gdo_paginate_size = lambda: 10
        method.gdo_max_results = lambda: 100
        params['search'].val('Quack-Events')
        self.assertEqual(1, len(method.get_table_result()))
        params['search'].val('no-such-tip')
        self.assertEqual([], method.get_table_result())

    def test_all_disables_pagination_outside_irc(self):
        method = tips()
        method.parameters()['all'].val('1')
        method._env_server = MagicMock()
        method._env_server.get_connector_name.return_value = 'web'
        self.assertFalse(method.gdo_paginated())
        with patch('gdo.table.MethodTable.MethodTable.gdo_execute', return_value='table'):
            self.assertEqual('table', method.gdo_execute())

    def test_all_is_refused_on_irc(self):
        method = tips()
        method.parameters()['all'].val('1')
        method._env_server = MagicMock()
        method._env_server.get_connector_name.return_value = 'irc'
        with patch.object(method, 'err', return_value='refused') as error:
            self.assertEqual('refused', method.gdo_execute())
        error.assert_called_once_with('err_tips_all_irc')

    def test_irc_default_remains_paginated(self):
        method = tips()
        method.parameters()
        method._env_server = MagicMock()
        method._env_server.get_connector_name.return_value = 'irc'
        self.assertTrue(method.gdo_paginated())
