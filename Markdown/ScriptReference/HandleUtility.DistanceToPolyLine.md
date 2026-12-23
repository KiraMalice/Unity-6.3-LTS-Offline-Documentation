---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.DistanceToPolyLine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.DistanceToPolyLine.html"
source_sha256: 91f6ec662b4233f6b88b5f6492ea479376b5a28464136b674f3f32a67bc3de0f
---

# [HandleUtility](HandleUtility.md).DistanceToPolyLine

## Declaration

```csharp
public static float DistanceToPolyLine(params Vector3[] points);
```

### Description

Returns the distance in pixels from the mouse pointer to a polyline.

Calculates the screen space distance from the mouse pointer to the multi segment line
that goes through the given world space points.  
  
Uses the current camera to determine the distance.  
  
Additional resources: [DistanceToLine](HandleUtility.DistanceToLine.md).
