---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SaveOpenScenes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SaveOpenScenes.html"
source_sha256: d8ff22f3b71fbe5bb3c7d396bfffa92ce4d6c68fe9c1890f40e1ec6ca7ee2a7f
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SaveOpenScenes

## Declaration

```csharp
public static bool SaveOpenScenes();
```

### Returns

**bool**
Returns true if all open Scenes are successfully saved.

### Description

Save all open Scenes.

**Note**: You must mark your Scenes as dirty to be able to save them. Use [EditorSceneManager.MarkAllScenesDirty](SceneManagement.EditorSceneManager.MarkAllScenesDirty.md) to do this.
