---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.GetSceneCullingMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.GetSceneCullingMask.html"
source_sha256: 6dbb5c1e9fe34e63fdb55ff2fa18e0d3d32a7f231b8a3e23bb09d70efa1ba830
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).GetSceneCullingMask

## Declaration

```csharp
public static ulong GetSceneCullingMask(SceneManagement.Scene scene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The scene to get the culling mask from. |

### Returns

**ulong**
The scene's current culling mask as a bitfield.

### Description

Return the culling mask set on the given Scene.

The culling mask for a Scene is used by Cameras to determine which Scenes should appear in the Cameras final render target.
Culling masks are stored as a bitfield.
