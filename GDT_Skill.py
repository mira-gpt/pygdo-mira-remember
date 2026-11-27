from pathlib import Path

from gdo.core.GDT_Select import GDT_Select


class GDT_Skill(GDT_Select):
    """Select a shared skill recipe by its Markdown filename."""

    directory = Path(__file__).resolve().parent / 'bootleg' / 'skills'

    @classmethod
    def skill_files(cls):
        return sorted((path for path in cls.directory.glob('*.md')
                       if path.is_file() and not path.is_symlink()),
                      key=lambda path: (path.stem.casefold(), path.stem))

    def gdo_choices(self):
        return {path.stem: path.stem for path in self.skill_files()}
