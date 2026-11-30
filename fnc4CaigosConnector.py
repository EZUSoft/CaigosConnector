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
# ...
# ...
import re
import os
from datetime import datetime
from urllib.parse import quote
from qgis.core import QgsNetworkAccessManager, QgsMessageLog
from qgis.PyQt.QtCore import QSettings, QUrl, QEventLoop

# ...
try:
# ...
    from .qt_compat import (
        QNetworkAccessManager, QNetworkRequest, QNetworkReply, exec_dialog, QTimer,
        HttpStatusCodeAttribute, RedirectionTargetAttribute
    )
    from .fnc4all import *
except ImportError:
# ...
    from qt_compat import (
        QNetworkAccessManager, QNetworkRequest, QNetworkReply, exec_dialog, QTimer,
        HttpStatusCodeAttribute, RedirectionTargetAttribute
    )
    from fnc4all import *

from os import path, remove

def EZU366C2CC3BAD145709B8EEEB611D1D6AA():
# ...
    return "CAIGOSKonnektor|" + EZUF9FB4AE0A2B44C8B8313441BFB307407() + '|' + Qgis.QGIS_VERSION

def EZUE10B0CEB743640C8B44DC0B9C4DA4C2D(zeit=0, debug=False):
    url = 'https://makobo.de/links/CAIGOSKonnektor.php?id=' + quote(EZU366C2CC3BAD145709B8EEEB611D1D6AA() + '|' + str(zeit))

    try:
        request = QNetworkRequest(QUrl(url))
        request.setRawHeader(b"User-Agent", b"QGIS-Plugin-ADXF2Shape")

        manager = QNetworkAccessManager()

        reply = manager.get(request)

        loop = QEventLoop()
        reply.finished.connect(loop.quit)

# ...
        timer = QTimer()
        timer.setSingleShot(True)

        def _on_timeout():
            if debug:
                print("CheckVersion: Timeout")
            if reply.isRunning():
                reply.abort()

        timer.timeout.connect(_on_timeout)
        timer.start(3000)   

# ...
        exec_dialog(loop)

        timer.stop()

# ...
        error_code = reply.error()

        if hasattr(QNetworkReply, 'NetworkError'):
            no_error = QNetworkReply.NetworkError.NoError   
        else:
            no_error = QNetworkReply.NoError                

        if error_code != no_error:
            if debug:
                print("CheckVersion Fehler:", reply.errorString())
        else:
            if debug:
                print("Request erfolgreich")

        reply.deleteLater()

    except Exception as e:
        if debug:
            print("CheckVersion Fehler:", e)



def EZU4F19AB03FE56453BBF806D186556FE91(dlURL, LokFileName):
# ...
# ...
# ...
# ...

    def EZU8AF930C5B9174FD197C62D72B02373C6(LokFileName, content):
# ...
        if path.exists(LokFileName):
            remove(LokFileName)
        out = open(LokFileName, 'wb')
        out.write(content)
        out.close()
        global mystat
        mystat = content[0:50]

    def onfinish():
        EZU8AF930C5B9174FD197C62D72B02373C6(LokFileName, reply.readAll())
        loop.quit()

# ...
    request = QNetworkRequest()
    request.setUrl(QUrl(dlURL))
    
# ...
    manager = QgsNetworkAccessManager.instance()
    
    reply = manager.get(request)
    reply.setParent(None)
    
    loop = QEventLoop()
    reply.finished.connect(onfinish)  
    exec_dialog(loop)
    
# ...
    status = reply.attribute(HttpStatusCodeAttribute) if HttpStatusCodeAttribute else None
    if status == 301:
        redirectUrl = reply.attribute(RedirectionTargetAttribute) if RedirectionTargetAttribute else None
        if redirectUrl:
            request = QNetworkRequest()
            request.setUrl(redirectUrl)
            manager = QgsNetworkAccessManager.instance()
            
            reply = manager.get(request)
            reply.setParent(None)
            
            loop = QEventLoop()
            reply.finished.connect(onfinish)  
            exec_dialog(loop)
    
    if path.exists(LokFileName):
        return path.getsize(LokFileName), reply.attribute(HttpStatusCodeAttribute) if HttpStatusCodeAttribute else None, mystat
    else:
        return None, reply.attribute(HttpStatusCodeAttribute) if HttpStatusCodeAttribute else None
    reply.deleteLater()    


def EZU2CC2ED60E16A4317BA8BEBE4D6120301(Sonstiges=None, bOnline=True, bAnzeigen=False):
# ...

    dummy = 'https://www.makobo.de/links/Caigos_Fehler.php?'
    try:
        QgsMessageLog.logMessage(traceback.format_exc().replace("\n", chr(9)) + (chr(9) + Sonstiges if Sonstiges else ""), 'EZUSoft:Error')
        print("LZF:" + traceback.format_exc().replace("\n", chr(9)) + (chr(9) + Sonstiges if Sonstiges else ""))
    except:
        print ("Fehler: subLZF") 
        pass

    try:
        if bOnline:
            exc_type, exc_obj, exc_tb = sys.exc_info()
            fname = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
            tb_lineno = exc_tb.tb_lineno
            sFehler = fname + '$' + str(tb_lineno) + '$' + str(exc_obj) + ('$' + Sonstiges if Sonstiges else '')
            sFehler = sFehler.replace(" ", '_')
            
            check = dummy + EZU11DE7CED39F2439E803B738E6E678716() + "|" + str(QGIS_VERSION_INT) + ":" + EZUF9FB4AE0A2B44C8B8313441BFB307407() + ":" + sFehler
            EZU4F19AB03FE56453BBF806D186556FE91(check, EZUE2CC6C01835941909C82368EAB1CE1E2() + 'test.zip')
    except Exception as e:
# ...
# ...
# ...
        debuglog("subLZF: Online-Fehlermeldung fehlgeschlagen: %s" % e)  # nosec B110
    if bAnzeigen:
        msgbox("LZF:" + traceback.format_exc().replace("\n", chr(9)) + (chr(9) + Sonstiges if Sonstiges else ""))
    else:
        EZUC8DCB02F1A8145AF82C8A69A43E0529B("LZF:" + traceback.format_exc().replace("\n", chr(9)) + (chr(9) + Sonstiges if Sonstiges else ""))   


def EZU765F003A443242CFAC8F3F367CC94165(sSQL):
    s = sSQL.replace("||", "+")
    s = s.replace('!=', '<>')
    s = re.sub(r'cast\((.*?)\)', "'XXX'", s) 
    return s


    
def EZU3311744BFDFB478CBE981B15F33460B0(sSQL):
    s = sSQL.replace("||", "+")
    return s


def EZUC7AA96B394624996A75241F4F6A0A0C2(sSQL):
    s = sSQL.replace("TOP 100 PERCENT", "")
    return s    

    
def EZU50464908A0F8417AA7B9045C4E9B1F6A():
# ...
# ...
    s = QSettings("EZUSoft", EZU366C2CC3BAD145709B8EEEB611D1D6AA())
    try:
        return int(s.value("cgserverart"))
    except:
        return 0


def EZU51B3FDFA62764BDA9B7CED2681A70937():
# ...
# ...
    s = QSettings("EZUSoft", EZU366C2CC3BAD145709B8EEEB611D1D6AA())
    try:
        if int(s.value("cgserverart")) == 0: 
            return "Postgres"
        if int(s.value("cgserverart")) == 1: 
            return "MSSQL"
        if int(s.value("cgserverart")) == 2: 
            return "ORACLE"
    except:
        return "Postgres"

        
    
def EZU5067C1BD7E924D33B7D7B27226119B84():
    return "V " + EZUF9FB4AE0A2B44C8B8313441BFB307407()

    
def EZUDDCC484E3DC3474889FE69ED76A61E8F(): 
    if os.path.exists(os.path.dirname(__file__) + '/00-debug.txt'):  
        return True
    else:
        return False

    
def EZU11DE7CED39F2439E803B738E6E678716():
    s = QSettings("EZUSoft", EZU366C2CC3BAD145709B8EEEB611D1D6AA())
    s.setValue("-id-", EZU6F6315D895BC410ABCE5C02C6E0C5F14((EZU366C2CC3BAD145709B8EEEB611D1D6AA() + "ID=%02i%02i%02i%02i%02i%02i") % (time.localtime()[0:6])))
    return s.value("–id–", "") 

    
def tr(message):
    return message  

 
def EZUAC62A428AD734562A807B0FF8D792A61(intCG=None, sStatus=None):
    s = QSettings("EZUSoft", EZU366C2CC3BAD145709B8EEEB611D1D6AA())
    sVersion = "-"
    if not sStatus:
        sStatus = " - Onlineversion"
        if s.value("status", "") == '':
            sStatus = " - Offlineversion"   
        else:
            if s.value("status", "") == 'man':
                sStatus = " - Lizenzversion" 
            else:
                if s.value("status", "") != 'ok':
                    sStatus = " - Demoversion"
    if not intCG:
        intCG = int(s.value("cgversion", -1))
    if intCG == 0:
        sVersion = "11.2"
    if intCG == 1:        
        sVersion = "16-19.2"
    if intCG == 2:        
        sVersion = "ab 19.3"
    return "CAIGOS Importer für Version " + sVersion + "   (PlugIn Version " + EZU5067C1BD7E924D33B7D7B27226119B84() + ")" + sStatus


# ...
def EZU6703A5CA606B48D3823A591742FCA367(fname):
# ...
# ...
# ...
# ...
# ...
# ...
# ...
    try:
        import win32api
    except:
        return None
    propNames = ('Comments', 'InternalName', 'ProductName',
        'CompanyName', 'LegalCopyright', 'ProductVersion',
        'FileDescription', 'LegalTrademarks', 'PrivateBuild',
        'FileVersion', 'OriginalFilename', 'SpecialBuild')

    props = {'FixedFileInfo': None, 'StringFileInfo': None, 'FileVersion': None}

    try:
# ...
        fixedInfo = win32api.GetFileVersionInfo(fname, '\\')
        props['FixedFileInfo'] = fixedInfo
        props['FileVersion'] = "%d.%d.%d.%d" % (fixedInfo['FileVersionMS'] / 65536,
                fixedInfo['FileVersionMS'] % 65536, fixedInfo['FileVersionLS'] / 65536,
                fixedInfo['FileVersionLS'] % 65536)

# ...
# ...
        lang, codepage = win32api.GetFileVersionInfo(fname, '\\VarFileInfo\\Translation')[0]

# ...
# ...

        strInfo = {}
        for propName in propNames:
            strInfoPath = '\\StringFileInfo\\%04X%04X\\%s' % (lang, codepage, propName)
# ...
            strInfo[propName] = win32api.GetFileVersionInfo(fname, strInfoPath)

        props['StringFileInfo'] = strInfo
    except:
        EZU2CC2ED60E16A4317BA8BEBE4D6120301()

    return props  

    
def EZU7E0D638197C34356A2E45006516F0C4F(servEXE):
    try:
        sFileDate = datetime.fromtimestamp(float(os.path.getmtime(servEXE))).strftime("%Y%m%d")
        sV = EZU6703A5CA606B48D3823A591742FCA367(servEXE)
        if sV:
            sV = sV['StringFileInfo']['FileVersion']
            ss = sV.split('.')
            return ss[0] + '.' + ss[1], sFileDate
        else:
            return 'API_FEHLER', sFileDate
    except:
        EZU2CC2ED60E16A4317BA8BEBE4D6120301()
        return 'FEHLER', sFileDate


