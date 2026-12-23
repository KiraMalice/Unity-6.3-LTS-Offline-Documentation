---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraEditorUtils.TryGetSensorGateFrustum.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraEditorUtils.TryGetSensorGateFrustum.html"
source_sha256: 800db4f938acef970fda8aed5657982c1153fd19d53199762747abc30034824d
---

# [CameraEditorUtils](CameraEditorUtils.md).TryGetSensorGateFrustum

## Declaration

```csharp
public static bool TryGetSensorGateFrustum(Camera camera,
Vector3[] near,
Vector3[] far,
out float frustumAspect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | Camera to use. |
| near | The corners of the near plane. (A minimum size of 4 elements is required.) |
| far | The corners of the far plane. (A minimum size of 4 elements is required.) |
| frustumAspect | The aspect ratio of the frustrum. |

### Returns

**bool**
Whether the frustrum was calculated.

### Description

Calculate the frustrum corners from the sensor physical properties, without taking gate fitting into account.
To get the actual frustum with gate fit adjustment, use [CameraEditorUtils.TryGetFrustum](CameraEditorUtils.TryGetFrustum.md).
This method is equivalent to [CameraEditorUtils.TryGetFrustum](CameraEditorUtils.TryGetFrustum.md) for non-physical cameras.  
  
Corners are calculated in this order: left bottom, left top, right top, right bottom.
