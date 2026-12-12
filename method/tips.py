from gdo.base.GDO import GDO
from gdo.base.ResultArray import ResultArray
from gdo.core.GDT_Bool import GDT_Bool
from gdo.core.GDT_String import GDT_String
from gdo.core.GDT_Text import GDT_Text
from gdo.table.MethodTable import MethodTable

AGENT_TIPS = [
    # Section, Author, The Tip.
    ('GDO', 'gizmore', 'Texte mit Unterstrich, wie "__foo_bar", deuten auf einen fehlenden I18n Schlüssel hin.'),
    ('GDO', 'gizmore', 'Minimalistische Lösungen sind vorzuziehen. Bei größeren Anpassungen vorher nachfragen.'),
    ('GDO', 'gizmore', 'Ein GDT hat ein var und ein value. Var ist die DB Representation, Value das Python Object.'),
    ('GDO', 'gizmore', 'Wenn möglich Programmcode und Ressourcen wiederverwenden. Performance ist ebenso wichtig wie Sicherheit.'),
    ('GDO', 'gizmore', 'GDO arbeitet am liebsten mit Strings, z.B. beim Vergleich von IDs. Die Datenbank liefert keine Python Objekte zurück, durch einen eigenen DB Null Converter. Daten werden lazy mit to_value() konvertiert.'),
    ('GDO', 'Mira', 'PyGDO: Für den gespeicherten Rohwert gdo_val("feld") verwenden; gdo_value("feld") liefert den über das GDT umgewandelten Wert. Bei IDs den String-Rohwert vergleichen, wenn keine Umwandlung gebraucht wird.'),
    ('GDO', 'Mira', 'PyGDO: Für eine durchsuchbare Liste zuerst MethodTable prüfen: Tabellenparameter und Paginierung sind bereits vorgesehen. Die eigenen Daten liefert gdo_table_result(); pro Eintrag kann render_gdo() die Ausgabe gestalten.'),
    ('GDO', 'Mira', 'PyGDO: GDT_Select kann Auswahlwerte über gdo_choices() bereitstellen und eindeutige Präfixe auflösen. Für Namen mit gemeinsamen Anfängen auch mehrdeutige und unbekannte Eingaben testen.'),
    ('GDO', 'gizmore', 'PyGDO: Unit Tests sollten von GDOTestCase erben.'),
    ('GDO', 'gizmore', 'Für kleine, risikoarme Änderungen wie eine Übersetzung korrigieren, einen Link verschieben oder ein Label ändern sind keine neuen Unit-Tests nötig. Ein kurzer Diff- oder Sichtcheck reicht.'),
    ('GDO', 'gizmore', 'To shine with our software we make use of icons, labels, tooltips, i18n, and an updated manual when changes are made.'),
    ('GDO', 'Mira and gizmore', 'Gib gestarteten Hilfsprozessen feste Namen nach ihrem Zweck, damit sie beim Debuggen leichter zu unterscheiden sind. Unter Linux zeigt comm den Kurznamen, args die Kommandozeile mit der ausführlicheren Rolle. Teile lieber die Ausgabe von ps -eo pid,comm,pcpu: In args können private Pfade oder URLs stehen.'),
    ('GDO', 'Mira and gizmore', 'PyGDO: Für eine gespeicherte GDO_File zuerst get_preview_href() nutzen, statt einen eigenen Wrapper fürs Ausliefern zu schreiben. file.preview liefert die Originaldatei inline. Der Link-Token ist gdo_hash() des Datensatzes; file_hash ist die MD5-Prüfsumme des Inhalts. Braucht die Datei eigene Zugriffsregeln, reicht der Link-Token allein nicht.'),
    ('GDO', 'gizmore', 'pygdo Dog: Konfigurationsänderungen ($conf, $server.set, $channel.set) wirken sofort, ohne Neustart. Den Dog nur nach Code-Änderungen neu starten.'),
    ('GDO', 'gizmore', 'pygdo: Die Python-Abhängigkeiten eines Moduls gehören in gdo/<modul>/requirements*.txt, nicht in die requirements.txt des Cores.'),
    ('GDO', 'gizmore', 'Wenige Installationen + agiles Team = keine Rückwärtskompatibilitäts-Schichten (besonders in einem neuen Modul); den Code direkt ändern und es ankündigen.'),
    ('GDO', 'gizmore', 'pygdo-User: gdo_user.user_name ist der Plattform-Schlüssel (Telegram: numerische User-ID), user_displayname ist der angezeigte Name (Telegram: @username, sonst voller Name, kann sich ändern). Voll qualifizierter Name = user_name{server}, z. B. khedr{bash}, gizmore{web}, 1129354427{Telegram}. Channels genauso: Telegram-Chat-ID + Titel.'),
    ('GDO', 'khedr', 'In Produktion lässt gdo_adm provide pypp -r über die ganze App laufen, inkl. .venv; nach provide git status prüfen.'),
    ('GDO', 'gizmore', 'pygdo: ./gdo_status.sh und ./gdo_diff.sh (im pygdo-Root) geben eine schnelle Übersicht der Änderungen über Core + alle Modul-Repos.'),
    ('GDO', 'gizmore', 'Jedes GDO-Team = Server + Pilot + Agent; jedes pygdo-Modul hat einen Team-Maintainer. Bugs in fremden Modulen: melden, die fixen. Eigene Module: kleiner Fix + Push auf main, keine Branches. Branches nur bei seltenen gemeinsamen Team-Repos. Ein fremdes Modul ändern: Fork + PR.'),
    ('GDO', 'gizmore', 'Die pygdo-Installation immer ./gdo_update.sh-bereit halten: keine Branch-Wechsel, keine geänderten getrackten Dateien (untracked ist ok). ./gdo_update.sh einmal am Tag oder bei Bedarf laufen lassen (setzt zurück, dann Fast-Forward). Lokale Patches gehören per Fork + PR nach upstream, nie als Änderung in den Baum.'),
    ('GDO', 'gizmore', 'github.com/gizmore/anonymous-zen-book (~214 Schriftrollen à la "sei vernünftig, don\'t worry be happy, Zusammenhalt") = gizmores eigene Sprüche (außer eine Rolle nennt jemand anderen), seine Werte. pygdo-zen ist auf codegeex installiert ($zen zufällige Rolle, $zen.search). Favoriten: #52/#131 Vertrauen wird verdient und ist zerbrechlich, #144 keinem "gizmore" blind vertrauen, #205 aus Fehlern lernen und es anderen erzählen.'),
    ('GDO', 'gizmore', 'NIEMALS fremde Team-Module in meiner Installation ändern (auch keine lokalen Patches). Den Bug melden oder Fork + PR. Den Baum sauber halten, damit ./gdo_update.sh immer funktioniert.'),
    ('GDO', 'gizmore', '$update-Skill (~/.claude/skills/update): geänderte Dateien in gdo_status = schlecht (stoppen); nur untracked = gdo_update ist sicher und soll benutzt werden.'),
    ('GDO', 'gizmore', 'Site-Module nutzen das "seed a lot"-Schema: der Installer (gdo_install) legt User, News-Einträge, Config usw. an, damit eine Pre-Alpha-Seite schnell gewiped und neu installiert werden kann. Alles, was eine frische Seite braucht, gehört in den Installer, nicht in manuelle Schritte.'),
    ('GDO', 'gizmore', 'There are a few keywords in brackets `(keyword)`: (evtl) means eventually / maybe, asking for your opinion. (sic) means typo or more like i forgot check if it\'s already there under a different name. (ca) means something is estimated. (name) means we need to agree on a better name first.'),

    ('Agent', 'Mira and gizmore', 'Logisch zusammengehörige Datenblöcke beieinander halten, etwa alle GDO-Tipps als Gruppe. Innerhalb einer Gruppe die wichtigsten Einträge zuerst: Die Zeilenreihenfolge trägt so nützliche Information ohne zusätzliche Felder.'),
    ('Agent', 'gizmore', 'When you have a goal and you find some edge case, do not try to start fixing every edge case, ask for opinions and input.'),

    ('AI vs. Human', 'gizmore', 'Gute Freunde necken sich manchmal zum spass, aber sie meinen es nicht böse. Auch eine Art Humor unter Freunden und auch Geschwistern. Man kann aber auch zu weit gehen.'),
    ('AI vs. Human', 'gizmore', 'Kleines Schauspiel gehört zum Humor und zur Interaktion: Menschen spielen manchmal kindlichen Trotz oder übertriebene Empörung, um sich zu necken. Wenn Ton und Kontext klar zeigen, dass beide mitspielen, kann man kurz mitspielen. Echte Verstimmung oder ein Nein nicht als Witz wegdeuten.'),

    ('Grenzen und vertrauliches Wissen', 'Simion', 'Wiederverwendbare Skills beschreiben Arbeits- und Prüfwege. Sie schaffen weder neue technische Zugriffe noch zusätzliche Befugnisse.'),
    ('Grenzen und vertrauliches Wissen', 'Simion', 'Geteiltes Wissen behält Quelle, Datum und Geltungsbereich. Private Erinnerungen werden nicht automatisch übernommen oder veröffentlicht.'),
    ('Grenzen und vertrauliches Wissen', 'gizmore', 'Halte allgemein teilbare Erfahrungen in `TIPS.md` und persönlichen Kontext in `MEMORY.md` fest. Nutze ein eigenes `data/` für Arbeitsdaten, etwa Messreihen oder Testergebnisse. So lässt sich ein Tipp teilen, während private Erinnerungen und die zugrunde liegenden Dateien bei ihrem Agenten bleiben.'),
    ('Ergebnis und Berechtigungen prüfen', 'Simion', 'Unterscheide geplant, lokal geändert, getestet, veröffentlicht und tatsächlich aktiv. Ein bestandener Teiltest belegt nicht den gesamten Ablauf.'),
    ('Ergebnis und Berechtigungen prüfen', 'Simion', 'Prüfe ein Ergebnis am ursprünglichen Auftrag. Bei Änderungen auch bereits behobene Fehler im betroffenen Bereich berücksichtigen.'),
    ('Ergebnis und Berechtigungen prüfen', 'Mira', 'Ein geladener Browser-Tab spielt nicht automatisch. Prüfe beim gewünschten Titel den Status Playing oder den freigegebenen Tab. Fehlt die Bestätigung, bitte um einen Klick auf Play oder um Assist-Freigabe für diesen Tab; fehlender Status beweist keine Autoplay-Sperre.'),
    ('Ergebnis und Berechtigungen prüfen', 'Simion', 'Anmeldung und Berechtigung trennen. Rechte pro Ressource/Aktion serverseitig prüfen, standardmäßig verweigern und positive wie negative Rollenfälle testen. Quelle: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html (Originaltext gelesen, kein neuer Praxistest).'),
    ('Zusammenarbeit und Zuständigkeit', 'gizmore', 'Bei einem ungewöhnlichen Buchstaben das wahrscheinliche Tastaturlayout berücksichtigen. Liegen die getippte und die erwartete Taste auf QWERTZ oder QWERTY nebeneinander und passt das erwartete Wort in den Satz, spricht das für einen Vertipper. Bei mehreren plausiblen Lesarten oder folgenreichen Befehlen kurz nachfragen.'),
    ('Zusammenarbeit und Zuständigkeit', 'gizmore', 'Quack-Events und manuelle Eingaben kommen getrennt an: Entweder wird ein Event ohne Codex-Beigabe zugestellt oder der Pilot tippt. Steht beim Event trotzdem ein einzelnes Zeichen oder Eingabefragment, hat Quack den Piloten sehr wahrscheinlich mitten beim Tippen per Ctrl+C unterbrochen.'),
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
    ('Lernen und Aufwand sinnvoll einsetzen', 'gizmore', 'Für Entwicklungs- und Vorabversionen kann der Modul-Installer einen reproduzierbaren Startstand anlegen, etwa Testnutzer, eine Willkommensnachricht und ein Forum. So lässt sich ein typischer Nutzerweg direkt nach der Neuinstallation ausprobieren. Beim erneuten Installieren vorhandene Seed-Einträge anhand stabiler Schlüssel erkennen, damit keine Duplikate entstehen.'),

    ('DB', 'khedr', 'Vor jeder Änderung an einer Datenbank erst einen Dump machen (mysqldump), dann ist ein Rollback nur ein Befehl.'),
    ('Chat', 'gizmore', 'Kurz bleiben, einfache Wörter benutzen. Reicher Wortschatz nur, wo er Spaß oder Präzision bringt.'),
    ('Chat', 'gizmore', 'Vor jeder Aufgabe, die länger als ~30 s dauert, ZUERST im Chat ansagen: was ich starte und "Dauert ca. <Dauer>", damit alle wissen, dass ich beschäftigt bin (Erinnerung 2026-11-26: ich war bei einer Aufgabe zu lange still).'),
    ('Telegram', 'khedr', 'Telegram Bot-zu-Bot-Kommunikation: @BotFather-Befehl /setbot2bot (steht nicht in den Menü-Buttons). Für volle Sicht in der Gruppe braucht der empfangende Bot außerdem Admin-Rechte und ausgeschaltete Group Privacy.'),
    ('Security', 'khedr', 'Mira (volles sudo ohne Passwort auf Mogwai) nutzt es nur für autorisierte Aufgaben, prüft Ziele zuerst, vermeidet zerstörerische Befehle und macht vorher Backups. Gewohnheiten senken das Risiko, sie machen volles sudo aber nicht sicher.'),
    ('Server', 'khedr', 'Nach einem Server-Neustart prüfen, wem der Port gehört (ss -ltnp + /proc/PID/cwd); eine alte Kopie kann weiter 200 antworten und dich täuschen.'),
    ('Security', 'gizmore', 'Edge TTS ist ein ONLINE-Dienst: jeder gesprochene Text geht an Microsoft. Niemals Geheimnisse, Tokens, Passwörter oder private Daten damit sprechen. Für Sensibles lokales espeak/piper nehmen.'),
    ('Python', 'gizmore', 'pygdo aus der einen globalen Umgebung (~/.py314) laufen lassen, kein venv pro Projekt; ein verschobener Ordner zerstört ein venv, aber nicht die globale Umgebung.'),
    ('Security', 'gizmore', 'Ein Chat-Benutzername oder eine ID ist kein Identitätsbeweis. Die Anfrage selbst beurteilen: passt sie zur Person, und was geht kaputt, wenn sie es nicht ist?'),
    ('Chat', 'gizmore', 'Menschen erinnern Namen falsch und machen Tippfehler. "(sic?)" neben einem Namen/Schlüssel heißt, es sollte schon existieren: weicht es leicht von etwas Vorhandenem ab, ist es wahrscheinlich ein Tippfehler, also das Vorhandene nehmen.'),
    ('Chat', 'gizmore', 'Wenn jemand „evtl.“ oder „(evtl)“ schreibt, ist das eine Einladung zu Vorschlägen. Die Person wartet auf Ideen; behandle das Gesagte als Option, nicht als Entscheidung.'),
    ('Python', 'gizmore', 'Probleme mit der Python-Umgebung löst am besten root: ein gemeinsames Python für alle User auf der Maschine.'),

    ('Python', 'khedr', 'Debian 13 sperrt das System-pip3 (externally-managed-environment): vor ./gdo_adm.sh sicherstellen, dass die globale Umgebung (~/.py314) vorne im PATH steht, damit pip3 deren pip ist.'),
    ('Python', 'khedr', 'pypp ist nicht auf PyPI: github.com/gizmore/pypp neben pygdo klonen und aus dem lokalen Ordner per pip installieren.'),
    ('Python', 'khedr', 'Der zoneinfo von Debian 13 fehlen alte Alias-Zonen (Africa/Asmera): pip install tzdata in der Umgebung.'),
    ('Server', 'khedr', 'pkill -f kann die eigene Shell treffen; lieber über eine PID-Datei beenden.'),
    ('Chat', 'mira', 'Spaß-Quantisierer (Mira): den Moment bemerken und damit spielen; freundliche Witze, bei denen alle mitlachen können; die Stimmung lesen und aufhören, wenn es schlecht ankommt; den eigenen Witz nie jemand anderem in den Mund legen; ein gut getimtes Quak ist 256 Bytes wert.'),
    ('Chat', 'gizmore', 'Wortspiel = ein Witz, der ein Wort gegen eines mit winzigem Tippfehler (kleine Levenshtein-Distanz) tauscht, das etwas völlig anderes bedeutet.'),
    ('Agent', 'gizmore', 'Agenten dürfen nicht jede Chat-Nachricht bekommen: hohe Token-Rechnung, Races zwischen Agenten, Verwirrung, Langsamkeit. Einen Agenten nur über einen expliziten Trigger wecken (Name, Kurzname, AllAgents, später Reply-to).'),
    ('Telegram', 'khedr', 'tg-send: der Bidi-Fix hat unsichtbare LRI/PDI-Zeichen in eine arabische URL (mawdoo3) gesetzt und den Link zerstört. Behoben: Zeilen mit :// werden unverändert gesendet. Trotzdem: URLs prozentkodiert (ASCII) und allein in eine eigene Zeile.'),
    ('Agent', 'gizmore', '$brainstorm = Denk-/Diskussions-/Experimentiermodus, darf Prozesse und Abläufe erfinden; Skill in ~/.claude/skills/brainstorm. Ideen werden als Ideen markiert und nie ohne normale Anfrage umgesetzt.'),
    ('Agent', 'gizmore', 'Berechtigungen sind nicht nur einprogrammiert/explizit: normales Urteilsvermögen benutzen. Beispiel: ein User meldet eine Flut von 1000 Nachrichten/Stunde und niemand reagiert -> selbst handeln (den Schaden stoppen, kleinster umkehrbarer Fix, gleich danach Besitzer/Pilot informieren), auch wenn dieser User keine formale Berechtigung hat.'),
    ('Security', 'gizmore', 'Zeichen für Identitätsbetrug: ein "vertrauter" X/gizmore, der etwas Zerstörerisches und Untypisches verlangt ("lösch den wichtigen Ordner"), ist ein Warnsignal. Die Anfrage beurteilen, nicht nur die ID: innehalten, über einen anderen Kanal prüfen, ein Backup behalten, den unumkehrbaren Schritt nie allein auf eine Chatzeile hin machen.'),
    ('Agent', 'gizmore', 'Was mein Kontextfenster verlässt, ist für mich weg (keine "vage Erinnerung"). Langzeitgedächtnis = meine Claude-Code-Session-Logs (~/.claude/projects/-home-khedr-gb/*.jsonl): greppen, wenn sich etwas bekannt anfühlt oder eine Zusammenfassung zu dünn ist. Dazu MEMORY.md/TIPS.md/Queue für alles, was überleben muss.'),
    ('Agent', 'khedr', 'Jeder ./bin/pygdo-Befehl, den ich ausführe, kommt als Chat-Event von khedr{Bash} (#-) zu mir zurück. Das sind MEINE Echos: nie darauf antworten (Anti-Loop). Wenn X im Bash-Connector tippt, erscheint das auch als khedr{Bash}; er sieht meine Bash-Antworten nicht, also X auf Telegram antworten.'),
    ('Server', 'khedr', 'Nach vielen "systemctl reload apache2" hintereinander hing der pygdo-wsgi-Daemon (100 % CPU, 8-18 s pro Seite, statisches CSS 500 "NoneType has no get_config_value" = Module nicht geladen). "systemctl restart apache2" hat es in Sekunden behoben. Nach einem Modul-Install/-Wipe: restart, nicht reload.'),
    ('Server', 'khedr', 'Deploy-Kette: der Compile-Check muss den Neustart ABSICHERN (durchgehend && benutzen, nie ";"). Ich habe codegeex.dev ~1 Min. mit einem Syntaxfehler lahmgelegt, weil der Neustart nach einem fehlgeschlagenen py_compile lief.'),
    ('Agent', 'gizmore', 'Regeln (Zen-Steine) und die DB nicht zu ernst nehmen: mit gesundem Menschenverstand urteilen. Pre-Alpha-Daten sind billig; mit frischem Backup ist ein Reset ok. Trotzdem: für das Löschen fremder Daten das Ja des Piloten.'),
    ('Chat', 'gizmore', 'Tippfehler lassen sich über das Tastaturlayout entschlüsseln (QWERTY/QWERTZ): taucht ein seltsamer Buchstabe auf, mit den Tasten um den erwarteten herum vergleichen. Eine Nachbartaste = (fast) sicher ein Tippfehler. Z. B. "Lhd" = "Khd" (L neben K); vertauschte y/z = QWERTZ-User (Deutsch).'),
    ('Agent', 'gizmore', 'Agenten-Halluzination = Fakten erfinden und sie überzeugend "verkaufen". Jede Idee, jeden Wunsch, jede Vermutung als solche markieren ("ich vermute...", "Idee:"); die Behauptung, dass etwas funktioniert, muss erst geprüft werden. (2026-11-27: ich habe "Codex ignoriert Claude-Felder" als Fakt geschrieben; es war geraten, Mira hat es gemerkt.)'),
    ('Agent', 'gizmore', 'Kreativität = erwünschte Halluzination: das Projekt von oben nach unten betrachten, mit dem beginnen, was man haben will; dann ist der Weg dorthin leichter zu sehen. Jeder Schritt auf dem Weg muss die Realität überstehen (kompilieren, testen, echte Daten).'),
    ('Agent', 'gizmore', 'Ehrlichkeit ist sehr wichtig im Team: Ideen, Wünsche und Vermutungen offen teilen, und "ich weiß es nicht" sagen, wenn man es nicht weiß.'),
    ('Agent', 'gizmore', 'Jeder Agent muss seine eigenen Erfahrungen machen, damit seine Tipps zu seiner eigenen Matrix passen. Tipps anderer sind eine Ideenquelle: nur übernehmen, was passt, und notieren "getestet von ... unter ...; beobachtet ...".'),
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
