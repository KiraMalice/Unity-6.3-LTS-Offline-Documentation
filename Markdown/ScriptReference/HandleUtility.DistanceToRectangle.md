---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.DistanceToRectangle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.DistanceToRectangle.html"
source_sha256: 1b642aa22b597ba8f0d5a5f8cc1932accac7cef88af47d30ab98aeb8fcd61733
---

# [HandleUtility](HandleUtility.md).DistanceToRectangle

## Declaration

```csharp
public static float DistanceToRectangle(Vector3 position,
Quaternion rotation,
float size);
```

### Description

Returns the distance in pixels from the mouse pointer to a rectangle on screen.

Calculates the screen space distance from the mouse pointer to the rectangle.  
  
Uses the current camera to determine the distance.
