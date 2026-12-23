---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.IExternalCodeEditor.SyncIfNeeded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.IExternalCodeEditor.SyncIfNeeded.html"
source_sha256: 4fec2cab65a60b38f0f998a9a9321de5a24360a63a1ad1b2607c490eff76fd91
---

# [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md).SyncIfNeeded

## Declaration

```csharp
public void SyncIfNeeded(string[] addedFiles,
string[] deletedFiles,
string[] movedFiles,
string[] movedFromFiles,
string[] importedFiles);
```

### Parameters

| Parameter | Description |
| --- | --- |
| addedFiles | Added files through Unity's UI. |
| movedFiles | Files that was added but has been moved. |
| movedFromFiles | Same list as movedFiles, but contains the location of where these was moved from. |
| importedFiles | Imported files, which were not added through Unity's UI. |

### Description

When you change Assets in Unity, this method for the current chosen instance of [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md) parses the new and changed Assets.
