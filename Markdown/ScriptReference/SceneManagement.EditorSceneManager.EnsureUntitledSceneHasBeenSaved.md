---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.EnsureUntitledSceneHasBeenSaved.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.EnsureUntitledSceneHasBeenSaved.html"
source_sha256: 79182e7bf03834235276ab4df2ab8e3e31f1de26cea7d86fdbb1eb56c4343554
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).EnsureUntitledSceneHasBeenSaved

## Declaration

```csharp
public static bool EnsureUntitledSceneHasBeenSaved(string dialogContent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dialogContent | Text shown in the save dialog. |

### Returns

**bool**
True if the Scene is saved or if there is no Untitled Scene.

### Description

Shows a save dialog if an Untitled Scene exists in the current Scene manager setup.

Call this method if a process in your Editor code requires that the Untitled Scene is saved. If the user selects Cancel then the process can be aborted.
Returns true if the Scene is saved or if there is no Untitled Scene. Returns false if the user cancels the save dialog.
