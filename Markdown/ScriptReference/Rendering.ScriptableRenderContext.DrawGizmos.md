---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableRenderContext.DrawGizmos.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableRenderContext.DrawGizmos.html"
source_sha256: 247e88ca24a09cc11418ea60386c948d8f8c29735139f0b0fee93aa2b569ffee
---

# [ScriptableRenderContext](Rendering.ScriptableRenderContext.md).DrawGizmos

## Declaration

```csharp
public void DrawGizmos(Camera camera,
Rendering.GizmoSubset gizmoSubset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | The camera of the current view. |
| gizmoSubset | Set to GizmoSubset.PreImageEffects to draw Gizmos that should be affected by postprocessing, or GizmoSubset.PostImageEffects to draw Gizmos that should not be affected by postprocessing. See also: [GizmoSubset](Rendering.GizmoSubset.md). |

### Description

Schedules the drawing of a subset of Gizmos (before or after post-processing) for the given Camera.
