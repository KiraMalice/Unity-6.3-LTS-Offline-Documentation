---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Launcher.LaunchFile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Launcher.LaunchFile.html"
source_sha256: 92e13a48a6ff3740c88fc8b42d47c1c198ef45738fe24f8fec4ef8d69c2b936e
---

# [Launcher](WSA.Launcher.md).LaunchFile

## Declaration

```csharp
public static void LaunchFile(WSA.Folder folder,
string relativeFilePath,
bool showWarning);
```

### Parameters

| Parameter | Description |
| --- | --- |
| folder | Folder type where the file is located. |
| relativeFilePath | Relative file path inside the specified folder. |
| showWarning | Shows user a warning that application will be switched. |

### Description

Launches the default app associated with specified file.

Note: if the application associated with file is the same as the one performing the launch, Windows won't open a new application, instead it will simply invoke OnActivated event in App.xaml.[cs/cpp] file.
