---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.GetRelativePointVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.GetRelativePointVelocity.html"
source_sha256: caea6822aa7635a1077e7076c77cc6486e8e32a33e4ef9b491234c15e71393f6
---

# [Rigidbody2D](Rigidbody2D.md).GetRelativePointVelocity

## Declaration

```csharp
public Vector2 GetRelativePointVelocity(Vector2 relativePoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| relativePoint | The local space point to calculate velocity for. |

### Description

The velocity of the rigidbody at the point `Point` in local space.

GetRelativePointVelocity will take the angularVelocity of the rigidbody into account when calculating the velocity.
