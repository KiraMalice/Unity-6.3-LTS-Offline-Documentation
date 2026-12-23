---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.PointOnLineParameter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.PointOnLineParameter.html"
source_sha256: f720b93869e666fac4bac7b66cf289159f947f710cc53f8df1df283f7cfd329f
---

# [HandleUtility](HandleUtility.md).PointOnLineParameter

## Declaration

```csharp
public static float PointOnLineParameter(Vector3 point,
Vector3 linePoint,
Vector3 lineDirection);
```

### Description

Returns the parameter for the projection of the `point` on the given line.

The return value can be negative if the projected point is in negative `lineDirection` relative to the `linePoint/`
Additional resources: [ProjectPointLine](HandleUtility.ProjectPointLine.md).
