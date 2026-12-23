---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.SceneCullingMasks.DefaultSceneCullingMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.SceneCullingMasks.DefaultSceneCullingMask.html"
source_sha256: 64c4ed9344e8a10daf521399d05cd372a59251a55a9283c9bf6ad38c5bc91dc9
---

# [SceneCullingMasks](SceneManagement.SceneCullingMasks.md).DefaultSceneCullingMask

## Declaration

```csharp
public static ulong DefaultSceneCullingMask;
```

### Description

Specifies the default culling mask for a Scene. Use the bits from this Scene culling mask for objects that you want to render in both in the Game view and the Scene view.

All normal Scenes start with this culling mask by default. The Scenes created through [EditorSceneManager.NewPreviewScene](SceneManagement.EditorSceneManager.NewPreviewScene.md) get their own unique Scene culling mask which is why the GameObjects in those Scenes do not show up in the Scene view and Game view by default.
