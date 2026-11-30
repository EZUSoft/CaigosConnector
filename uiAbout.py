# -*- coding: utf-8 -*-
"""
/***************************************************************************
 A QGIS plugin
CaigosConnector: Connect CAIGOS-GIS with QGIS
        copyright            : (C) 2026 by EZUSoft
        email                : qgis (at) makobo.de
 ***************************************************************************/
/***************************************************************************
 *                                                                         *
 *   This program is free software; you can redistribute it and/or modify  *
 *   it under the terms of the GNU General Public License as published by  *
 *   the Free Software Foundation; either version 2 of the License, or     *
 *   (at your option) any later version.                                   *
 *                                                                         *
 ***************************************************************************/
"""

# ...
# ...
# ...
# ...
# ...
from qgis.utils import os, sys
from qgis.PyQt import uic
from qgis.PyQt.QtCore import QDir
from qgis.PyQt.QtWidgets import QDialog, QApplication

# ...
try:
# ...
    from .qt_compat import exec_dialog
    from .fnc4all import *
    from .fnc4CaigosConnector import *
except ImportError:
# ...
    from qt_compat import exec_dialog
    from fnc4all import *
    from fnc4CaigosConnector import *

d = os.path.dirname(__file__)
QDir.addSearchPath("CaigosConnector", d)

FORM_CLASS, _ = uic.loadUiType(os.path.join(
    os.path.dirname(__file__), 'uiAbout.ui'))

   
class uiAbout(QDialog, FORM_CLASS):
    def __init__(self, parent=None):
# ...
        super(uiAbout, self).__init__(parent)
# ...
# ...
# ...
# ...
# ...
        self.setupUi(self)
        s = self.lblLink.text()
        s = s.replace("$$Homepage$$", "https://www.makobo.de/links/Home_CaigosConnector.php?id=" + EZU11DE7CED39F2439E803B738E6E678716())
        s = s.replace("$$Daten$$", "https://www.makobo.de/links/Daten_CaigosConnector.php?id=" + EZU11DE7CED39F2439E803B738E6E678716())
        s = s.replace("$$Forum$$", "https://www.makobo.de/links/Forum_CaigosConnector.php?id=" + EZU11DE7CED39F2439E803B738E6E678716())
        s = s.replace("$$Doku$$", "https://www.makobo.de/links/Dokumentation_CaigosConnector.php?id=" + EZU11DE7CED39F2439E803B738E6E678716())
        self.lblLink.setText(s)

  
