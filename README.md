# The Settlers 5 – Novator12 DFF Tool für Blender

Blender-Add-on zum Importieren, Bearbeiten, Animieren und Exportieren von Gebäuden, Kanonen und Einheiten aus *The Settlers 5: Heritage of Kings* (*Die Siedler – Das Erbe der Könige*).

**Aktueller Stand:** Novator12 DFF Plugin Blender v5 **3.2.1** für **Blender 5.0.1** unter Windows.

Das Add-on verarbeitet RenderWare-Modelle (`.dff`) und Animationen (`.anm`) über ein lesbares JSON-Zwischenformat. Für die Umwandlung zwischen Binärformat und JSON wird die mitgelieferte `S5Converter.exe` aus dem Projekt von [mcb5637](https://github.com/mcb5637/S5Converter) verwendet.

| [Gebäude](#gebäude) | [Kanonen und Ballisten](#kanonen-und-ballisten) | [Einheiten](#units) |
|:---:|:---:|:---:|
| [![Fabrik mit Kran und Werkhof](images/PB_Factory.png)](#gebäude) | [![Fahrbare Balliste mit vier Rädern](images/PV_Ballista1.png)](#kanonen-und-ballisten) | [![Handwerker in Schrittstellung](images/PU_Crafter.png)](#units) |
| `PB_Factory` | `PV_Ballista1` | `PU_Crafter` |

## Handbuch

Das [englische Handbuch zum Novator12 DFF Tool (PDF)](docs/handbook/Settlers_5_Blender_Plugin_Handbook_EN.pdf) führt dich mit Blender-Abbildungen vom ersten Import bis zum Export. Wenn du bereits ein Modell bearbeitest, kannst du direkt beim passenden Beispiel einsteigen.

- **Kapitel 1–3** erklären die Installation und zeigen, wie Meshes, UVs, Bones und Animationsdaten zusammenhängen.
- **Kapitel 4–9** begleiten dich durch die Arbeit an `PB_Factory`. Für die eigenständige `PV_Ballista1` findest du den Import in Abschnitt 5.4, die zweite Textur in 6.4 und die Prüfung der Animationsspuren in 8.5.
- **Kapitel 10–14** zeigen an `pu_leadersword4`, wie du eine Unit importierst, Gewichte bearbeitest und die Selection Sphere prüfst.
- **Kapitel 15–17** helfen dir beim Nachschlagen von Menübefehlen, Fehlermeldungen und Fachbegriffen.

## Funktionsumfang

Die erste Version für Blender 2.79 war auf Gebäude ausgelegt. In Blender 5.0.1 kannst du jetzt auch Kanonen und Einheiten mit Skinning bearbeiten, Animationen importieren und exportieren sowie BinMesh-Daten direkt in den **Geometry Tools** erzeugen.

### Gebäude

- Import und Export von Gebäudemodellen als `.dff` oder `.json`
- Import und Export von Gebäudeanimationen als `.anm` oder `.json`
- Aufbau und Erhalt von Frames, Armature, Bones, HAnim, Atomics und Geometry-Daten
- Building- und Decal-Effekte im **Bone Manager**, bei animierten Schnee- und Decal-Flächen auch mit **Tag**
- Materialzuordnung pro Mesh mit UV-Transformation, Dual-Texturierung, Ambient, Specular, Diffuse und Alpha-Texturen
- Eigene UV-Map für Schnee und Auswahl des zweiten Texturtyps über **Auto**, **Snow** oder **Spec**
- Erweiterte Auswahl an Partikeleffekten, Erkennung importierter Varianten und Erhalt der ursprünglichen Emitter-Daten
- Erzeugung und Prüfung von Bounding Spheres für den Export

### Kanonen und Ballisten

Modelle wie `PV_Ballista1` sind im Spiel bewegliche Einheiten. Ihre Räder und Aufbauten bestehen aus starren Meshes, die jeweils einem Frame zugeordnet sind. Verwende deshalb für Modell und Animation die **Building**-Befehle.

- Import und Export von `PV_*`-Modellen mit HAnim-NodeIDs von `500` bis `599`
- Eigene Drehpunkte für Räder und bewegliche Aufbauten
- Additive Zweittextur für Glanzlichter über **Second Texture** mit dem Typ **Spec**

### Units

- Import und Export von skinned Unit-Modellen als `.dff` oder `.json`
- Aufbau der Unit-Armature und Bone-Hierarchie
- Skinning über Vertex Groups, normalisierte Gewichte und Armature Modifier
- Import und Erhalt der Unit-Selection-Sphere
- Automatische, mit dem Unit-Mesh verknüpfte Geometry-Tool-Einträge aus den importierten Material- und BinMesh-Daten
- Kantige Blender-Darstellung bei separatem Erhalt der ursprünglichen DFF-Normalen für den Export
- Export der vier stärksten gültigen Bone-Einflüsse pro Vertex mit normalisierten Gewichten
- Import von Unit-Animationen auch im Format `CompressedAnim`

### Animationen

- Separate Befehle für Building- und Unit-Animationen als `.anm` oder `.json`
- Export der aktiven Action (**Active Action**) oder aller Actions der ausgewählten Armature (**All Actions**)
- Einstellung der Bildrate pro Action und Auswahl des Animations-Roots über die Hierarchie oder das Dateinamensuffix bei Gebäuden und Kanonen
- Kombination von **XYZ Euler** und **Quaternion** in einer Action, etwa für Räder und Fahrgestell

### Blender-Werkzeuge

Öffne im 3D Viewport die Sidebar mit `N`.

| Tab | Aufgabe |
|---|---|
| **Armature Tools** | Frame-Reihenfolge und doppelte HAnim-NodeIDs prüfen, Frames unter Beibehaltung der NodeIDs neu nummerieren |
| **Bone Tools** | Building- und Decal-UserData im **Bone Manager** verwalten |
| **Sphere Tools** | Bounding Spheres erzeugen und prüfen |
| **Particle Tools** | Effekte einem Bone zuweisen, wechseln oder entfernen |
| **Geometry Tools** | Materialien mit **Sync from Mesh** abgleichen, lose Vertices entfernen, UVs prüfen und korrigieren sowie indexierte TriStrip-BinMeshes prüfen und erzeugen |
| **Scene Tools** | Szene mit **Clear Scene** leeren |

Im **Dope Sheet > Action Editor** findest du unter **Sidebar (`N`) > Animation Tool** die **FPS Configuration** und die **Animation Track Validation**. **Validate** vergleicht die geplante Reihenfolge der ANM-Spuren mit der HAnim-Reihenfolge des Modells. Bei Abweichungen kannst du die Reihenfolge für den Export mit **Restructure** anpassen. Die Keyframes der Action bleiben dabei erhalten.

## Voraussetzungen

- Blender **5.0.1**
- Windows für den dokumentierten Binär-Konverter-Workflow
- vollständiger Add-on-Ordner `Novator12_DFF_Plugin_Blender_v5`
- die im Add-on enthaltene `S5Converter.exe`, wenn `.dff` oder `.anm` gelesen beziehungsweise geschrieben werden sollen
- Schreibzugriff auf einen separaten Arbeits- und Exportordner

## Installation

1. Verwende nach Möglichkeit das veröffentlichte Add-on-ZIP.
2. Wenn du das Repository direkt verwendest, packe nur den Ordner `BlenderPlugin/Novator12_DFF_Plugin_Blender_v5` als Add-on. Im ZIP muss `Novator12_DFF_Plugin_Blender_v5` der oberste Plugin-Ordner sein.
3. Achte darauf, dass Python-Module, der Unterordner `Comfort` und `S5Converter.exe` in ihrer ursprünglichen relativen Struktur bleiben.
4. Öffne in Blender **Edit > Preferences > Add-ons**.
5. Wähle im Add-ons-Menü **Install from Disk** und installiere das ZIP.
6. Suche nach `Novator12` oder `DFF` und aktiviere **Novator12 DFF Plugin Blender v5**.
7. Prüfe anschließend die neuen Einträge unter **File > Import** und **File > Export** sowie die Sidebar-Tabs im 3D Viewport (`N`).

> [!NOTE]
> Die aktuelle Oberfläche verwendet bei den Building-Menüeinträgen die Schreibweise `Buidling`. Das ist die tatsächliche Beschriftung des Add-ons und kein Fehler dieser README.

## Menüs

| Daten | File > Import | File > Export |
|---|---|---|
| Gebäude und Kanonen (`.dff/.json`) | `Novator-Import-Buidling` | `Novator-Export-Buidling` |
| Gebäude- und Kanonenanimationen (`.anm/.json`) | `Novator-Import-Buidling-Anm` | `Novator-Export-Buidling-Anm` |
| Units (`.dff/.json`) | `Novator-Import-Unit` | `Novator-Export-Unit` |
| Unit-Animationen (`.anm/.json`) | `Novator-Import-Unit-Anm` | `Novator-Export-Unit-Anm` |

## Bekannte Einschränkungen und Sicherheit

- Der Animationsexport schreibt Positionen und Quaternionen. Bewahre die `.blend` auf, wenn du später die ursprünglichen Euler-Kurven bearbeiten möchtest. Setze bei ganzen Radumdrehungen Zwischenkeys, damit die Drehrichtung erhalten bleibt.
- Änderungen an der Bone-Hierarchie oder an Vertex Groups können die Zuordnung der Skin-Daten verändern. Prüfe die Gewichte nach dem erneuten Import.
- Prüfe Animationen, Materialeffekte und die Selektion zusätzlich im Spiel. Die Blender-Vorschau bildet das Spielverhalten nur teilweise ab.
- Imports fügen Objekte zur bestehenden Szene hinzu. Arbeite auf Kopien und exportiere in einen separaten Ordner.

> [!WARNING]
> **Clear Scene** entfernt ohne Bestätigungsdialog alle Objekte und Actions der Blender-Datei und bereinigt ungenutzte Daten. Speichere deine Arbeit vorher.

## Projektstruktur

```text
BlenderPlugin/
  Novator12_DFF_Plugin_Blender_v5/   # installierbares Add-on-Paket
docs/
  handbook/                          # englisches PDF-Handbuch
images/                              # Vorschaubilder für die README
README.md
CONTRIBUTING.md
CODE_OF_CONDUCT.md
SECURITY.md
```

## Herkunft, Beiträge und Community

Das JSON/DFF-/ANM-Verfahren baut auf dem [S5Converter von mcb5637](https://github.com/mcb5637/S5Converter) auf. Die Grundidee des Blender-Zwischenworkflows orientiert sich außerdem an Kimichuras älterem Siedler-5-Plugin `shokimpexp_rigid.py`, das in der Modding-Community geteilt wurde.

- Community: [Siedler MP Server auf Discord](https://discord.gg/b28BsKz)
- Fehler und Funktionswünsche: [GitHub Issues](https://github.com/Novator12/s5_BlenderPlugin/issues)
- Beiträge: [CONTRIBUTING.md](CONTRIBUTING.md)
- Sicherheitsmeldungen: [SECURITY.md](SECURITY.md)

Das Projekt befindet sich weiterhin in Entwicklung. Sichere Blender-Dateien, Quelldateien und Exporte regelmäßig in getrennten Backups.
