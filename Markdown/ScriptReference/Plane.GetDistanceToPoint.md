---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Plane.GetDistanceToPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Plane.GetDistanceToPoint.html"
source_sha256: 7ef5a235af5c90d1f20c5b9fcf29951ea07add9a80e99b788af89b7f610c9fe3
---

# [Plane](Plane.md).GetDistanceToPoint

## Declaration

```csharp
public float GetDistanceToPoint(Vector3 point);
```

### Description

Returns a signed distance from plane to point.

The value returned is positive if the point is on the side of the plane into which the plane's
normal is facing, and negative otherwise.
