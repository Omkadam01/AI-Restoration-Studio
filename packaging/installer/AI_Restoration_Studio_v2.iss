; AI Restoration Studio v2.0 — Inno Setup 6 Installer Script
; Per-user installation (no admin privileges required).
; Preserves user-generated inspection data and PDF reports on uninstall.
;
; Compile from repository root:
;   & "$env:LOCALAPPDATA\Programs\Inno Setup 6\ISCC.exe" packaging\installer\AI_Restoration_Studio_v2.iss

#define MyAppName "AI Restoration Studio"
#define MyAppVersion "2.0.0"
#define MyAppPublisher "AI Restoration Studio"
#define MyAppExeName "AI-Restoration-Studio-v2.0.0-Windows.exe"
#define RepoRoot "..\.."

[Setup]
AppId={{A4B6AC9E-E6CF-4B56-9B56-91A6843297CC}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} v{#MyAppVersion}
AppPublisher={#MyAppPublisher}
DefaultDirName={localappdata}\Programs\AI Restoration Studio
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
OutputDir=output
OutputBaseFilename=AI-Restoration-Studio-v2.0.0-Setup
SetupIconFile={#RepoRoot}\src\assets\ai_restoration_studio_logo.ico
UninstallDisplayIcon={app}\{#MyAppExeName}
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
PrivilegesRequired=lowest
CloseApplications=yes
VersionInfoVersion=2.0.0.0
VersionInfoCompany={#MyAppPublisher}
VersionInfoDescription={#MyAppName} v2.0.0 Installer
VersionInfoProductName={#MyAppName}
VersionInfoProductVersion={#MyAppVersion}

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional shortcuts:"; Flags: checkedonce

[Files]
Source: "{#RepoRoot}\dist\{#MyAppExeName}"; DestDir: "{app}"; Flags: ignoreversion
Source: "{#RepoRoot}\src\assets\ai_restoration_studio_logo.ico"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{autoprograms}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; WorkingDir: "{app}"; IconFilename: "{app}\ai_restoration_studio_logo.ico"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; WorkingDir: "{app}"; IconFilename: "{app}\ai_restoration_studio_logo.ico"; Tasks: desktopicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "Launch {#MyAppName} v{#MyAppVersion}"; Flags: nowait postinstall skipifsilent
