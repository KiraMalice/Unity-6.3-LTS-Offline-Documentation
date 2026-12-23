---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SaveScenes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SaveScenes.html"
source_sha256: 50e5cfd44136cd5c2c0558324614cc5bdc787eb3977f73e2d477b15c41656fc5
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SaveScenes

## Declaration

```csharp
public static bool SaveScenes(Scene[] scenes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scenes | List of Scenes that should be saved. |

### Returns

**bool**
True if the save succeeded. Otherwise false.

### Description

Save a list of Scenes.

If an unsaved Scene is part of the list of Scenes, a save dialog appears requesting the location the Scene should be saved in.
