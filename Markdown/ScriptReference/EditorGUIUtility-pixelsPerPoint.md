---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility-pixelsPerPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility-pixelsPerPoint.html"
source_sha256: 22920e9eef3a1e1b349a391ce90a0a10e3eca6b8a337a1ee9e6236cade5ee333
---

# [EditorGUIUtility](EditorGUIUtility.md).pixelsPerPoint

## Declaration

```csharp
public static float pixelsPerPoint;
```

### Description

The scale of GUI points relative to screen pixels for the current view  
  
This value is the number of screen pixels per point of interface space. For instance, 2.0 on retina displays. Note that the value may differ from one view to the next if the views are on monitors with different UI scales.

Additional resources: [PixelsToPoints](EditorGUIUtility.PixelsToPoints.md), [PointsToPixels](EditorGUIUtility.PointsToPixels.md), [GUIStyleState.scaledBackgrounds](GUIStyleState-scaledBackgrounds.md).
