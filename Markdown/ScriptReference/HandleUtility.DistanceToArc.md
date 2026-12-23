---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.DistanceToArc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.DistanceToArc.html"
source_sha256: b28fdfe7177718984e6305d8fb775ae3bffd194476b8efbcef5269ab1ba92b05
---

# [HandleUtility](HandleUtility.md).DistanceToArc

## Declaration

```csharp
public static float DistanceToArc(Vector3 center,
Vector3 normal,
Vector3 from,
float angle,
float radius);
```

### Description

Returns the distance in pixels from the mouse pointer to a 3D section of a disc.

Calculates the screen space distance from the mouse pointer to the disc section at given world
space `position` with the given `radius` and `normal`. The disc section is defined by
`from` vector and the `angle` in degrees.  
  
Uses the current camera to determine the distance.  
  
Additional resources: [DistanceToDisc](HandleUtility.DistanceToDisc.md), [DistanceToCircle](HandleUtility.DistanceToCircle.md).
