from gdo.base.Method import Method
from gdo.core.GDT_String import GDT_String
from gdo.mira_remember.method.skills import SKILLS


class skill(Method):
    @classmethod
    def gdo_trigger(cls):
        return 'skill'

    def gdo_parameters(self):
        return [GDT_String('name').not_null().positional()]

    def gdo_execute(self):
        name = self.param_val('name').casefold()
        for entry in SKILLS:
            if entry[0].casefold() == name:
                return self.reply('msg_mira_remember_skill', entry)
        return self.err('err_mira_remember_skill_missing', (self.param_val('name'),))
