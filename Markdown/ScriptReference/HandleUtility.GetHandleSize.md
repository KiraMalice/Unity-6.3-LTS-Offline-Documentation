---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.GetHandleSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.GetHandleSize.html"
source_sha256: 3cda9887082b3667b41dc79c5c271a8c00b026a61cf55cc2c69925dfe8d2fae6
---

# [HandleUtility](HandleUtility.md).GetHandleSize

## Declaration

```csharp
public static float GetHandleSize(Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position of the handle in 3d space. |

### Returns

**float**
A constant screen-size for the handle, based on the distance between from the supplied handle's position to the camera.

### Description

Get world space size of a manipulator handle at given position.

Uses the current camera to calculate suitable size.
