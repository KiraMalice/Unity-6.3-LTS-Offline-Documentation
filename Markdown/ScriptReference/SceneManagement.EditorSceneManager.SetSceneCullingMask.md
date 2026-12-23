---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SetSceneCullingMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SetSceneCullingMask.html"
source_sha256: 5844d30b79365ba39f0dbd88e1c81be923da030a0219914f2342451ea770cf78
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SetSceneCullingMask

## Declaration

```csharp
public static void SetSceneCullingMask(SceneManagement.Scene scene,
ulong sceneCullingMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scene | The scene to set the culling mask on. |
| sceneCullingMask | The value of the culling mask, stored as a bitfield. |

### Description

Set the culling mask on this scene to this value.
Cameras will only render objects in Scenes that have the same bits set in their culling mask.
