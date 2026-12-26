Set WshShell = CreateObject("WScript.Shell")
Set FSO = CreateObject("Scripting.FileSystemObject")
AppDir = FSO.GetParentFolderName(WScript.ScriptFullName)
WshShell.Run """" & AppDir & "\PsychAI_Scientist_Desktop.bat""", 0, False
