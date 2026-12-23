---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.DistanceToLine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.DistanceToLine.html"
source_sha256: 316fb1148f4baabb2b49736860787617b9f3e40f6d97c42f2bf7485bddb1e3a3
---

# [HandleUtility](HandleUtility.md).DistanceToLine

## Declaration

```csharp
public static float DistanceToLine(Vector3 p1,
Vector3 p2);
```

### Description

Returns the distance in pixels from the mouse pointer to a line.

Calculates the screen space distance from the mouse pointer to the line between `p1` and `p2/`
world space points.  
  
Uses the current camera to determine the distance.
