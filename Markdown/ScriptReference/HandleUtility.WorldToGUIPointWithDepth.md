---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.WorldToGUIPointWithDepth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.WorldToGUIPointWithDepth.html"
source_sha256: 1c5887734c90afa8a8297a134a7d3f61fd8f146300928f85739340962b250e92
---

# [HandleUtility](HandleUtility.md).WorldToGUIPointWithDepth

## Declaration

```csharp
public static Vector3 WorldToGUIPointWithDepth(Vector3 world);
```

### Parameters

| Parameter | Description |
| --- | --- |
| world | Point in world space. |

### Returns

**Vector3**
A Vector3 where the x and y values relate to the 2D GUI position. The z value is the distance in world units from the camera.

### Description

Convert a world space point to a 2D GUI position.

Uses the current camera to calculate the projection.  
  
Additional resources: [WorldToGUIPoint](HandleUtility.WorldToGUIPoint.md). [GUIPointToWorldRay](HandleUtility.GUIPointToWorldRay.md), [RaySnap](HandleUtility.RaySnap.md).
