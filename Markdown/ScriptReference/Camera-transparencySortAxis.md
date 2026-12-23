---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-transparencySortAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-transparencySortAxis.html"
source_sha256: b8b7f90997747148727834f4273f5a46987e61cd2ddb0f4cd07c108c6b195af6
---

# [Camera](Camera.md).transparencySortAxis

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public Vector3 transparencySortAxis;
```

### Description

An axis that describes the direction along which the distances of objects are measured for the purpose of sorting.

If the [TransparencySortMode](TransparencySortMode.md) of the [Camera](Camera.md) or [GraphicsSettings](Rendering.GraphicsSettings.md) are set to [TransparencySortMode.CustomAxis](TransparencySortMode.CustomAxis.md), the rendering pipeline evaluates the distance of the object along the axis specified by this property.  
  
This is used for sorting Renderer components when other, higher priority, criterias fail to distinguish the render order.  
  
This is a useful technique in 2.5D games or isometric games where the [SpriteRenderer](SpriteRenderer.md)s need to be sorted along the vertical screen axis. For this specific use case, set the TransparencySortMode to [TransparencySortMode.CustomAxis](TransparencySortMode.CustomAxis.md) and set the axis to (0.0f, 1.0f, 0.0f).
