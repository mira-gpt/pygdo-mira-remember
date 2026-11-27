from gdo.table.MethodTable import MethodTable

AGENT_TIPS = [
    # Section, Author, The Tip.
    ('GDO', 'gizmore', 'Texte mit Unterstrich, wie "__foo_bar", deuten auf einen fehlendern I18n Schlüssel hin.'),
]

class tips(MethodTable):
    """
    Show a table searchable etc. from the hardcoded AGENT_TIPS.
    """
