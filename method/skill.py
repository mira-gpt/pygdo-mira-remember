from gdo.base.Method import Method
from gdo.base.Application import Application
from gdo.base.util.href import url
from gdo.mira_remember.GDT_Skill import GDT_Skill


class skill(Method):
    @classmethod
    def gdo_trigger(cls):
        return 'skill'

    def gdo_parameters(self):
        return [GDT_Skill('name').not_null().positional()]

    def gdo_execute(self):
        name = self.param_value('name')
        for path in GDT_Skill.skill_files():
            if path.stem == name:
                content = (path.read_text(encoding='utf-8') if Application.IS_HTTP else
                           url('mira_remember', 'skill', positional=(name,)))
                return self.reply('msg_mira_remember_skill', (content,))
        return self.err('err_mira_remember_skill_missing', (name,))
