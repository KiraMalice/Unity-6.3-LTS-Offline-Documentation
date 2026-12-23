---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.DistanceToCircle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.DistanceToCircle.html"
source_sha256: f8d42f46922598f00bf4ca1518f7ffc3b39822705c1b20b82078a154cfbc74bb
---

# [HandleUtility](HandleUtility.md).DistanceToCircle

## Declaration

```csharp
public static float DistanceToCircle(Vector3 position,
float radius);
```

### Description

Returns the distance in pixels from the mouse pointer to a camera facing circle.

Calculates the screen space distance from the mouse pointer to the circle at given world
space `position` with the given `radius`. The circle is assumed to be facing the camera.  
  
Uses the current camera to determine the distance.  
  
Additional resources: [DistanceToDisc](HandleUtility.DistanceToDisc.md).
