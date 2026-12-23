---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.DistanceToDisc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.DistanceToDisc.html"
source_sha256: db51afdc38bbb6a9047f787994c2b20c7f02a3b4b791db2ff2d607c29371a60a
---

# [HandleUtility](HandleUtility.md).DistanceToDisc

## Declaration

```csharp
public static float DistanceToDisc(Vector3 center,
Vector3 normal,
float radius);
```

### Description

Returns the distance in pixels from the mouse pointer to a 3D disc.

Calculates the screen space distance from the mouse pointer to the disc (circle) at given world
space `position` with the given `radius` and `normal`.  
  
Uses the current camera to determine the distance.  
  
Additional resources: [DistanceToCircle](HandleUtility.DistanceToCircle.md).
