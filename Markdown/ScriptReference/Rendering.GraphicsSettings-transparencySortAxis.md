---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GraphicsSettings-transparencySortAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GraphicsSettings-transparencySortAxis.html"
source_sha256: 1455183a0295d001fc6f8f4bd412f6c2fb8a5db2d7afbe27a0e54e0bfc7b4144
---

# [GraphicsSettings](Rendering.GraphicsSettings.md).transparencySortAxis

## Declaration

```csharp
public static Vector3 transparencySortAxis;
```

### Description

An axis that describes the direction along which the distances of objects are measured for the purpose of sorting.

This is the default axis used by the rendering pipeline for sorting in [TransparencySortMode.CustomAxis](TransparencySortMode.CustomAxis.md) mode for all Cameras including the SceneView's. You may override this for each invididual Camera by calling [Camera.transparencySortAxis](Camera-transparencySortAxis.md) and [Camera.transparencySortMode](Camera-transparencySortMode.md) APIs.  
  
Additional resources: [TransparencySortMode](TransparencySortMode.md) enum, [Camera.transparencySortAxis](Camera-transparencySortAxis.md), [Camera.transparencySortMode](Camera-transparencySortMode.md).
