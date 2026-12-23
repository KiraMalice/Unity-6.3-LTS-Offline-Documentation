---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.DrawShadows.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.DrawShadows.html"
source_sha256: 397220a3392642093357139a00da150f362edb435040994ad4ad29c78f50789d
---

**Method group is Obsolete**

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).DrawShadows

## Declaration

```csharp
Obsolete 


public void DrawShadows(ref Rendering.ShadowDrawingSettings settings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | Specifies which set of shadow casters to draw, and how to draw them. |

### Description

Schedules the drawing of shadow casters for a single Light.

Please note that in the case of DrawShadows called multiple times for the same light and using split spheres, shadow casters whose shadow volumes are fully covered by an earlier split will be discarded in following splits for performance reasons. One should thus use the split with the smallest index in case of split overlaps.  
  
Additional resources: [CullingResults](Rendering.CullingResults.md), [ShadowDrawingSettings](Rendering.ShadowDrawingSettings.md).
