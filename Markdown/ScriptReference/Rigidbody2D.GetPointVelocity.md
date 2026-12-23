---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.GetPointVelocity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.GetPointVelocity.html"
source_sha256: 31dd7b28cee17805de8c3fdda4d32adef4b1e61204426f30f43b949df2e7acab
---

# [Rigidbody2D](Rigidbody2D.md).GetPointVelocity

## Declaration

```csharp
public Vector2 GetPointVelocity(Vector2 point);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | The global space point to calculate velocity for. |

### Description

The velocity of the rigidbody at the point `Point` in global space.

GetPointVelocity will take the angularVelocity of the rigidbody into account when calculating the velocity.
