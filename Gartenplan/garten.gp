##############################################################################
#
#  PROJEKT:   Gartenplan 1.0.2 fuer FreeGEOS
#  DATEI:     garten.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     garten.app
longname "Gartenplan"

# Kennung GART mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "GART"
tokenid    16506

type   appl, process, single
class  GProcessClass
appobj GApp

heapspace 8000
stack     8000

# Neue Bibliotheken nur unten anhaengen: In gespeicherten Plaenen
# stehen Verweise auf Klassen ueber die Nummer der Bibliothek.
library geos
library ui
library ansic
library grobj
library spool
library ruler
library bitmap
library spline
library text
library spell
library color
library impex

resource AppResource    ui-object
resource Interface      ui-object
resource FileMenuUI     ui-object
resource EditMenuUI     ui-object
resource OptionsMenuUI  ui-object
resource GeometryMenuUI ui-object
resource AttributeMenuUI ui-object
resource TextMenuUI     ui-object
resource ToolBarsUI     ui-object
resource PlanUI         ui-object
resource PlanBarUI      ui-object
resource PlanDlgUI      ui-object
resource PrevUI         ui-object
resource ICONRESOURCE   lmem read-only shared
resource StringsUI      lmem read-only shared
resource DocGroupUI     object
resource DocTempUI      object read-only shared
resource DispTempUI     ui-object read-only shared
resource BarBorderUI    ui-object read-only shared
resource BarAreaUI      ui-object read-only shared
resource BarPlantUI     ui-object read-only shared
resource BarTextUI      ui-object read-only shared
resource BarDialogUI    ui-object read-only shared
resource BarDoPlanUI    ui-object read-only shared
resource BarSetLineUI   ui-object read-only shared
resource BarSetAreaUI   ui-object read-only shared
resource BarSetPlanUI   ui-object read-only shared
resource BodyTempUI     object read-only shared

resource DocCode        code read-only shared
resource MathCode       code read-only shared
resource ObjCode        code read-only shared
resource SymCode        code read-only shared
resource AreaCode       code read-only shared
resource ToolCode       code read-only shared
resource ActCode        code read-only shared
resource BuildCode      code read-only shared
resource CmdCode        code read-only shared
resource PolyCode       code read-only shared
resource SunCode        code read-only shared
resource FrameCode      code read-only shared
resource ListCode       code read-only shared
resource BarCode        code read-only shared

# Klassen, die in der Dokumentdatei stehen (Reihenfolge nicht aendern)
export GBodyClass

# uebrige Klassen
export GDocumentClass
export GDisplayClass
export GHeadClass
export GPrevClass
export GBarClass
