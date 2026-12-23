---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SortingSettings-customAxis.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SortingSettings-customAxis.html"
source_sha256: 996c086d6503dea20f1b87579fb11b6a221497985ec2160d6c38004ea030f253
---

# [SortingSettings](Rendering.SortingSettings.md).customAxis

## Declaration

```csharp
public Vector3 customAxis;
```

### Description

Used to calculate distance to objects, by comparing the positions of objects to this axis.

When the sorting mode is set to Custom Axis, use this together with [worldToCameraMatrix](Rendering.SortingSettings-worldToCameraMatrix.md) and [cameraPosition](Rendering.SortingSettings-cameraPosition.md) to determine the distances to objects for sorting.  
  
Additional resources: [DrawingSettings](Rendering.DrawingSettings.md), ScriptableRenderContext.DrawRenderers.
