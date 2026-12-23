---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetClosestPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetClosestPoint.html"
source_sha256: f48cea4bb2ab58873d00c1da58d62af9cf2a83c7cce2f529ada8660a4c3362c6
---

# [ArticulationBody](ArticulationBody.md).GetClosestPoint

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public Vector3 GetClosestPoint(Vector3 point);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The point of interest. |

### Returns

**Vector3**
The point on the surfaces of all Colliders attached to this articulation body that is closest to the given one.

### Description

Return the point on the articulation body that is closest to a given one.

This returns the input point in case it was not possible to calculate the actual closest point for some reason.
