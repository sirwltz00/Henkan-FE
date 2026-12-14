#ifndef AppVersion
  #define AppVersion "1.1.1"
#endif

#define AppName "Henkan FE"
#define AppExe "HenkanFE.exe"
#define AppIcon "assets\brand\henkan-icon.ico"

[Setup]
AppId={{8A6B2DA1-6A44-4D7F-BF1B-4E4B3A10D67A}
AppName={#AppName}
AppVersion={#AppVersion}
AppPublisher=Henkan FE
DefaultDirName={localappdata}\Programs\Henkan FE
DefaultGroupName=Henkan FE
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64
OutputDir=dist\installers
OutputBaseFilename=Henkan-FE-Setup-v{#AppVersion}
SetupIconFile={#AppIcon}
UninstallDisplayIcon={app}\{#AppExe}
WizardStyle=modern
Compression=lzma2/ultra64
SolidCompression=yes
ChangesAssociations=no

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"; Flags: unchecked

[Files]
Source: "dist\Henkan-FE-Windows\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\Henkan FE"; Filename: "{app}\{#AppExe}"; IconFilename: "{app}\{#AppExe}"
Name: "{autodesktop}\Henkan FE"; Filename: "{app}\{#AppExe}"; IconFilename: "{app}\{#AppExe}"; Tasks: desktopicon

[Run]
Filename: "{app}\{#AppExe}"; Description: "Launch Henkan FE"; Flags: nowait postinstall skipifsilent
