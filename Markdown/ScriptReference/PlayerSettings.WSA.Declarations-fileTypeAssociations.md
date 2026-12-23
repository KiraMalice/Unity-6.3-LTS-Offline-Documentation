---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WSA.Declarations-fileTypeAssociations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WSA.Declarations-fileTypeAssociations.html"
source_sha256: 5af7471c4a956e1e8d2cecebabdf985f5ec8fddc92fb91b9e6051a1d2e8965a7
---

# [PlayerSettings.WSA.Declarations](PlayerSettings.WSA.Declarations.md).fileTypeAssociations

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static PlayerSettings.WSAFileTypeAssociations fileTypeAssociations;
```

### Description

The [file types](PlayerSettings.WSAFileTypeAssociations.md) to register the application as a default handler for.

If you set file associations, Windows can automatically launch your application when the user opens an associated file type.   
If you register the application as a file type handle, then it also [handles file activation events](https://docs.microsoft.com/en-us/windows/uwp/launch-resume/handle-file-activation#step-3-handle-the-activated-event).   
In the Editor, Unity displays this under **File and Protocol Associations** in [UWP Player Settings](../Manual/class-PlayerSettingsWSA.md). For information on Windows file type association, see [Microsoft's documentation](https://docs.microsoft.com/en-us/windows/win32/shell/fa-intro). Additional resources: [WSASupportedFileType](PlayerSettings.WSASupportedFileType.md).
