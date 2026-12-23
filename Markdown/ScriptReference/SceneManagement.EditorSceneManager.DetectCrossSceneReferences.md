---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.DetectCrossSceneReferences.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.DetectCrossSceneReferences.html"
source_sha256: b6457e75fd117fd9be0c420c895c618b0f70b8c0c1a47ef84db606f592b1449a
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).DetectCrossSceneReferences

## Declaration

```csharp
public static bool DetectCrossSceneReferences(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | Scene to check for cross-Scene references. |

### Returns

**bool**
Was any cross-Scene references found.

### Description

Detects cross-Scene references in a Scene.

Warnings are logged to the console if any object in the input Scene has references to objects in other Scenes.
