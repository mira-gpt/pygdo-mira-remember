from gdo.base.GDO import GDO
from gdo.base.ResultArray import ResultArray
from gdo.core.GDT_String import GDT_String
from gdo.core.GDT_Text import GDT_Text
from gdo.mira_remember.GDT_Skill import GDT_Skill
from gdo.table.MethodTable import MethodTable

SKILLS = [
    # name, section, author, prompt,
    ('boot', 'backup', 'gizmore', 'Graceful re-read of important data.'),
    ('remember', 'gizmore@wechall.net', 'Manage short-, mid- and long-term memory.'),
]

class SkillRow(GDO):
    def gdo_columns(self):
        return [GDT_String('name'), GDT_Text('description')]


class skills(MethodTable):
    @classmethod
    def gdo_trigger(cls):
        return 'skills'

    def gdo_table(self):
        return SkillRow.table()

    def gdo_table_result(self):
        rows = []
        for path in GDT_Skill.skill_files():
            lines = path.read_text(encoding='utf-8').splitlines()
            description = next((line.strip() for line in lines
                                if line.strip() and not line.lstrip().startswith('#')), '')
            rows.append(SkillRow.blank({'name': path.stem, 'description': description}))
        return ResultArray(rows, self.gdo_table())

    def gdo_search_name(self):
        return 'search'

    def gdo_search_positional(self):
        return True

    def render_gdo(self, row, mode):
        if mode.name == 'render_json':
            return super().render_gdo(row, mode)
        self._curr_table_row_id += 1
        description = row.gdo_val('description')
        suffix = f' - {description}' if description else ''
        return f"{self._curr_table_row_id}) {row.gdo_val('name')}{suffix}"
