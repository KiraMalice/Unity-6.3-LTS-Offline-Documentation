---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.MarkSceneDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.MarkSceneDirty.html"
source_sha256: 007c9b05dcad1b0b82354cc0077032b2564e2f34b29db1637eb153613333abc4
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).MarkSceneDirty

## Declaration

```csharp
public static bool MarkSceneDirty(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The Scene to be marked as modified. |

### Returns

**bool**
Whether the Scene was successfully marked as dirty.

### Description

Mark the specified Scene as modified.

This function marks the specified Scene in the Editor as modified (having unsaved changes).
