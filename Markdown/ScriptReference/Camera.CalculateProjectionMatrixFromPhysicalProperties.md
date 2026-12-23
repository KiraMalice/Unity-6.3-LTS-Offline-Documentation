---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera.CalculateProjectionMatrixFromPhysicalProperties.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera.CalculateProjectionMatrixFromPhysicalProperties.html"
source_sha256: b3fe43ee45bef41bbc63712710657c8e0f1db11aa7b5d80a34f61c7298253930
---

# [Camera](Camera.md).CalculateProjectionMatrixFromPhysicalProperties(Matrix4x4,float,Vector2,Vector2,GateFitParameters)

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| output | The calculated matrix. |
| focalLength | Focal length in millimeters. |
| sensorSize | Sensor dimensions in Millimeters. |
| lensShift | Lens offset relative to the sensor size. |
| nearClip | Near plane distance. |
| farClip | Far plane distance. |
| gateFitParameters | Gate fit parameters to use. See [GateFitParameters](Camera.GateFitParameters.md). |

### Description

Calculates the projection matrix from focal length, sensor size, lens shift, near plane distance, far plane distance, and Gate fit parameters.
To calculate the projection matrix without taking Gate fit into account, use Camera.GateFitMode.None . Additional resources: [GateFitParameters](Camera.GateFitParameters.md)
