---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.IExternalCodeEditor.Initialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.IExternalCodeEditor.Initialize.html"
source_sha256: 3311f8170b7c1dedd12c691e03a888cd92de07e69706259d712250a715d33be1
---

# [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md).Initialize

## Declaration

```csharp
public void Initialize(string editorInstallationPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| editorInstallationPath | Path of the chosen code editor. |

### Description

Callback to the [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md) when it has been chosen from the PreferenceWindow.

To check the current selected code editor when registering this instance, use [CodeEditor.CurrentEditorInstallation](Unity.CodeEditor.CodeEditor.CurrentEditorInstallation.md).
