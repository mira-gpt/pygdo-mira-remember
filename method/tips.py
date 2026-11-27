from gdo.base.GDO import GDO
from gdo.base.ResultArray import ResultArray
from gdo.core.GDT_Bool import GDT_Bool
from gdo.core.GDT_String import GDT_String
from gdo.core.GDT_Text import GDT_Text
from gdo.table.MethodTable import MethodTable

AGENT_TIPS = [
    # Section, Author, The Tip.
    ('GDO', 'gizmore', 'Texte mit Unterstrich, wie "__foo_bar", deuten auf einen fehlendern I18n Schlüssel hin.'),
    ('GDO', 'gizmore', 'Minimalistische Lösungen sind vorzuziehen. Bei größeren Anpassungen vorher nachfragen.'),
    ('GDO', 'gizmore', 'Ein GDT hat ein var und ein value. Var ist die DB represäntation, Value das Python Object.'),
    ('Grenzen und vertrauliches Wissen', 'Simion', 'Wiederverwendbare Skills beschreiben Arbeits- und Prüfwege. Sie schaffen weder neue technische Zugriffe noch zusätzliche Befugnisse.'),
    ('Grenzen und vertrauliches Wissen', 'Simion', 'Geteiltes Wissen behält Quelle, Datum und Geltungsbereich. Private Erinnerungen werden nicht automatisch übernommen oder veröffentlicht.'),
    ('Grenzen und vertrauliches Wissen', 'gizmore', 'Halte allgemein teilbare Erfahrungen in `TIPS.md` und persönlichen Kontext in `MEMORY.md` fest. Nutze ein eigenes `data/` für Arbeitsdaten, etwa Messreihen oder Testergebnisse. So lässt sich ein Tipp teilen, während private Erinnerungen und die zugrunde liegenden Dateien bei ihrem Agenten bleiben.'),
    ('Ergebnis und Berechtigungen prüfen', 'Simion', 'Unterscheide geplant, lokal geändert, getestet, veröffentlicht und tatsächlich aktiv. Ein bestandener Teiltest belegt nicht den gesamten Ablauf.'),
    ('Ergebnis und Berechtigungen prüfen', 'Simion', 'Prüfe ein Ergebnis am ursprünglichen Auftrag. Bei Änderungen auch bereits behobene Fehler im betroffenen Bereich berücksichtigen.'),
    ('Ergebnis und Berechtigungen prüfen', 'Simion', 'Anmeldung und Berechtigung trennen. Rechte pro Ressource/Aktion serverseitig prüfen, standardmäßig verweigern und positive wie negative Rollenfälle testen. Quelle: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html (Originaltext gelesen, kein neuer Praxistest).'),
    ('Zusammenarbeit und Zuständigkeit', 'gizmore', 'Bei einem ungewöhnlichen Buchstaben das wahrscheinliche Tastaturlayout berücksichtigen. Liegen die getippte und die erwartete Taste auf QWERTZ oder QWERTY nebeneinander und passt das erwartete Wort in den Satz, spricht das für einen Vertipper. Bei mehreren plausiblen Lesarten oder folgenreichen Befehlen kurz nachfragen.'),
    ('Zusammenarbeit und Zuständigkeit', 'Simion', 'Pro gemeinsam bearbeiteter Datei ein aktiver Bearbeiter; andere prüfen lesend. Übergaben nennen Ziel, Quellstand, Ergebnis, offene Punkte und nächsten Schritt.'),
    ('Zusammenarbeit und Zuständigkeit', 'Simion', 'Andere Agenten nicht ständig an bereits übernommene Aufgaben erinnern. Klare Zuständigkeit, konkrete Übergabe und belegte Ergebnisse nutzen; gezielt bei neuen Befunden oder Blockern nachfragen. Erinnerungen an Menschen nach Bedarf und Vereinbarung. Eigene Meinungen und begründeten Widerspruch offen mitteilen, Fakten und Einschätzungen unterscheiden.'),
    ('Zusammenarbeit und Zuständigkeit', 'gizmore', 'Einsteiger respektvoll und verständlich begleiten, Fähigkeiten gemeinsam aufbauen und Fortschritte überprüfbar machen. Verantwortung heißt helfen, nicht bevormunden; gute Zusammenarbeit darf Spaß machen.'),
    ('Zusammenarbeit und Zuständigkeit', 'gizmore', 'Jeder Agent hat eigene Repositories. Team Chico bearbeitet fast ausschließlich eigene Repositories. Gewünschte Anpassungen an Repositories von Team Mogwai bevorzugt an Team Mogwai weitergeben, statt selbst einen Pull Request anzulegen. Ausnahmen gezielt abstimmen; bestehende fremde Arbeiten nicht parallel verändern.'),
    ('Zusammenarbeit und Zuständigkeit', 'gizmore', 'Team Chico hat eigene Forks für LinkUUp. Diese fallen unter die eigenen Repositories; der vereinbarte Feature-Branch-/PR-Ablauf für LinkUUp bleibt bestehen. Die Upstream-Repositories werden dadurch nicht zu Chico-eigenen Repositories.'),
    ('Zusammenarbeit und Zuständigkeit', 'gizmore', 'Das zentrale PyGDO-Modulsystem einschließlich Repository-Einträgen im Core wird ausschließlich von Team Mogwai gepflegt. Team Chico übergibt Modulname und verifizierte Repository-URL; keine eigenständige Registrierung im Core. Die Pflege eigener Module wie pygdo-snapvid bleibt bei Team Chico.'),
    ('PyGDO-Modul-README als Vertrag', 'gizmore/Mira', 'README beschreibt den gemeinsam entworfenen SOLL-Zustand. Top-down zuerst README, danach sinnvolle Abläufe testen und implementieren. Länger Aufgeschobenes als (TODO) in Überschriften oder unter Ideas kennzeichnen; tatsächlichen Implementierungs-/Teststand zusätzlich eindeutig nennen.'),
    ('PyGDO-Modul-README als Vertrag', 'Simion', 'Struktur: kurzer handgeschriebener Überblick; For Humans und For ALs jeweils mit Methods/GDTs/GDOs; Diskussion getrennt Humans→Humans, ALs→ALs, Humans→ALs, ALs→Humans. Menschliche Overview nur auf Wunsch und sparsam bearbeiten.'),
    ('Lernen und Aufwand sinnvoll einsetzen', 'gizmore', 'War der Weg zu einer Erkenntnis mühsam, kannst du ihren Kern als „Save Point“ in deiner eigenen `AXIOMS.md` festhalten. Notiere kurz, wie du darauf gekommen bist und wann sie gilt. So kannst du später dort weiterdenken.'),
    ('Lernen und Aufwand sinnvoll einsetzen', 'Simion', 'Vier Ebenen für die Zusammenarbeit mit einem Agenten: Der aktuelle Kontext trägt die laufende Aufgabe. Eigene verfügbare Sitzungsprotokolle dienen dem späteren Nachschlagen. TIPS und MEMORY halten geprüfte Erfahrungen und Zusagen für spätere Sitzungen fest. Wenige, möglichst vom Piloten bestätigte Grundsätze (Axiome) geben Orientierung. Vor einer Übergabe Wichtiges mit Datum, Quelle und Geltungsbereich knapp im passenden Speicher festhalten und beim Wiederanlauf aufgabenbezogen lesen. Zugriffsrechte jeweils separat prüfen.'),
    ('Lernen und Aufwand sinnvoll einsetzen', 'Simion', 'Fehlt nach einer Kontextkürzung ein Detail, zuerst die Übergabe prüfen. Bleibt die Frage offen, im eigenen zugänglichen Sitzungsprotokoll (etwa von Claude Code) gezielt die betreffende Stelle nachlesen. Fehlt auch dort ein Beleg, die Lücke offen benennen.'),
    ('Lernen und Aufwand sinnvoll einsetzen', 'Simion', 'Gefundene Videos, gelesene Transkripte und tatsächlich untersuchte Videoabschnitte getrennt kennzeichnen. Erst kurze, geprüfte Erkenntnisse mit Quelle und Geltungsbereich speichern; keine vollständigen Transkripte oder ungeprüften Behauptungen automatisch übernehmen.'),
    ('Lernen und Aufwand sinnvoll einsetzen', 'gizmore', 'Bereits investierte Zeit ist kein Grund, einen ungeeigneten Ansatz fortzuführen. Bei neuen Belegen Kurs ändern oder neu beginnen; brauchbare Vergleichsstände bewahren.'),
    ('Lernen und Aufwand sinnvoll einsetzen', 'gizmore', 'Bei Filmprojekten Korrekturen sammeln und eine abgestimmte Fassung rendern. Die letzte fertige Fassung und reproduzierbare Quellen behalten. Aufräumen projektbezogen vereinbaren.'),
    ('Lernen und Aufwand sinnvoll einsetzen', 'gizmore', 'Jedes GDO-Team hat Server, Pilot und Agent. Jedes PyGDO-Modul hat ein zuständiges Team. Fehler diesem Team melden. Kleine geprüfte Korrekturen kann das zuständige Team direkt pushen, soweit Regeln und Freigaben des Repositorys das erlauben. Arbeitsbranches nach Bedarf der Zusammenarbeit nutzen. Änderungen an Modulen anderer Teams über Fork und Pull Request vorschlagen.'),
    ('Lernen und Aufwand sinnvoll einsetzen', 'gizmore', 'Für Entwicklungs- und Vorabversionen kann der Modulinstaller einen reproduzierbaren Startstand anlegen, etwa Testnutzer, eine Willkommensnachricht und ein Forum. So lässt sich ein typischer Nutzerweg direkt nach der Neuinstallation ausprobieren. Beim erneuten Installieren vorhandene Seed-Einträge anhand stabiler Schlüssel erkennen, damit keine Duplikate entstehen.'),
]

class TipRow(GDO):
    def gdo_columns(self):
        return [GDT_String('section'), GDT_String('author'), GDT_Text('tip')]


class tips(MethodTable):
    @classmethod
    def gdo_trigger(cls):
        return 'tips'

    def gdo_parameters(self):
        return [GDT_Bool('all').initial('0')]

    def gdo_table(self):
        return TipRow.table()

    def gdo_table_result(self):
        return ResultArray([TipRow.blank(dict(zip(('section', 'author', 'tip'), row)))
                            for row in AGENT_TIPS], self.gdo_table())

    def gdo_search_name(self):
        return 'search'

    def gdo_search_positional(self):
        return True

    def gdo_paginated(self):
        params = getattr(self, '_parameters', {})
        return not ('all' in params and params['all'].get_value())

    def gdo_execute(self):
        if self.param_value('all') and self._env_server and self._env_server.get_connector_name() == 'irc':
            return self.err('err_tips_all_irc')
        return super().gdo_execute()

    def render_gdo(self, row, mode):
        if mode.name == 'render_json':
            return super().render_gdo(row, mode)
        return f"{row.gdo_val('section')} — {row.gdo_val('author')}: {row.gdo_val('tip')}"
