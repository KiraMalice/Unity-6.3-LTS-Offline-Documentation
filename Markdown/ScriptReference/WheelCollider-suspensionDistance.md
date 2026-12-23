---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelCollider-suspensionDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelCollider-suspensionDistance.html"
source_sha256: c4a47503a29140782b4cc69afe8763511afd07b9280d89c86b47e04724297fab
---

# [WheelCollider](WheelCollider.md).suspensionDistance

[Switch to Manual](../Manual/class-WheelCollider.md "Go to WheelCollider Component in the Manual")

## Declaration

```csharp
public float suspensionDistance;
```

### Description

Maximum extension distance of wheel suspension, measured in local space.

Suspension always extends downwards the local y-axis.
Suspension travel will be scaled by the transform's scale.
The value `suspensionDistance` is the distance that the wheel travels as it moves along the local up vector of the rigid body from the coordinate of the wheel center at maximum spring elongation to the coordinateof the wheel center at maximum spring compression. It is expressed in metres.
The range of suspension travel will be scaled by the transform's scale.
