from gdo.base.GDO import GDO
from gdo.base.ResultArray import ResultArray
from gdo.core.GDT_String import GDT_String
from gdo.core.GDT_Text import GDT_Text
from gdo.table.MethodTable import MethodTable

SKILLS = [
    ('boot', 'gizmore@wechall.net', 'Graceful re-read of important data.'),
    ('remember', 'gizmore@wechall.net', 'Manage short-, mid- and long-term memory.'),
]

class SkillRow(GDO):
    def gdo_columns(self):
        return [GDT_String('name'), GDT_String('creator'), GDT_Text('description')]


class skills(MethodTable):
    @classmethod
    def gdo_trigger(cls):
        return 'skills'

    def gdo_table(self):
        return SkillRow.table()

    def gdo_table_result(self):
        return ResultArray([SkillRow.blank(dict(zip(('name', 'creator', 'description'), row)))
                            for row in SKILLS], self.gdo_table())

    def gdo_search_name(self):
        return 'search'

    def gdo_search_positional(self):
        return True

    def render_gdo(self, row, mode):
        if mode.name == 'render_json':
            return super().render_gdo(row, mode)
        return f"{row.gdo_val('name')} — {row.gdo_val('creator')}: {row.gdo_val('description')}"
