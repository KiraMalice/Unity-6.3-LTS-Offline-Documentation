---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.FocalLengthToFieldOfView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.FocalLengthToFieldOfView.html"
source_sha256: 7227001e239eb80e6996d1db1474f826f10731a50e15efb20cc6cb251fa7e961
---

# [Camera](Camera.md).FocalLengthToFieldOfView

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public static float FocalLengthToFieldOfView(float focalLength,
float sensorSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| focalLength | Focal length in millimeters. |
| sensorSize | Sensor size in millimeters. Use the sensor height to get the vertical field of view. Use the sensor width to get the horizontal field of view. |

### Returns

**float**
field of view in degrees.

### Description

Converts focal length to field of view.
