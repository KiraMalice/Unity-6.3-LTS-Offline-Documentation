---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.FieldOfViewToFocalLength.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.FieldOfViewToFocalLength.html"
source_sha256: d0529366ad14ec0c7e66ad2fc1a868a069b03070871571b6cbf36b05dc5ec220
---

# [Camera](Camera.md).FieldOfViewToFocalLength

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public static float FieldOfViewToFocalLength(float fieldOfView,
float sensorSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fieldOfView | field of view in degrees. |
| sensorSize | Sensor size in millimeters. |

### Returns

**float**
Focal length in millimeters.

### Description

Converts field of view to focal length. Use either sensor height and vertical field of view or sensor width and horizontal field of view.
