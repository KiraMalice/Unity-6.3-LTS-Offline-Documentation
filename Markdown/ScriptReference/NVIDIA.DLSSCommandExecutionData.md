---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSCommandExecutionData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSCommandExecutionData.html"
source_sha256: 538fbf4b566915368cd8558e25ab96d9562d66069f877984b7e890a22e139ed5
---

# DLSSCommandExecutionData

struct in
UnityEngine.NVIDIA

/

Implemented in:[UnityEngine.NVIDIAModule](UnityEngine.NVIDIAModule.md)

## Declaration

```csharp

```

### Description

Represents the state of a DLSSContext. If you call Device.ExecuteDLSS, Unity sends the values in this struct to the runtime. After this, you can change the values in this struct without any side effects.

### Properties

| Property | Description |
| --- | --- |
| [invertXAxis](NVIDIA.DLSSCommandExecutionData-invertXAxis.md) | Indicates if the X axis is inverted. Set to 0 or 1. |
| [invertYAxis](NVIDIA.DLSSCommandExecutionData-invertYAxis.md) | Indicates if the Y axis is inverted. Set to 0 or 1. |
| [jitterOffsetX](NVIDIA.DLSSCommandExecutionData-jitterOffsetX.md) | The x-axis jitter camera offset in device coordinates. |
| [jitterOffsetY](NVIDIA.DLSSCommandExecutionData-jitterOffsetY.md) | The y-axis jitter camera offset in device coordinates. |
| [mvScaleX](NVIDIA.DLSSCommandExecutionData-mvScaleX.md) | If you set the DLSSFeatureFlags.MVLowRes flag, this value indicates the scale (smaller) of the motion vector buffer input texture used in the x-axis. |
| [mvScaleY](NVIDIA.DLSSCommandExecutionData-mvScaleY.md) | If you set the DLSSFeatureFlags.MVLowRes flag, this value indicates the scale (smaller) of the motion vector buffer input texture used in the y-axis. |
| [preExposure](NVIDIA.DLSSCommandExecutionData-preExposure.md) | Specifies a pre exposure multiplier for the input color texture. |
| [reset](NVIDIA.DLSSCommandExecutionData-reset.md) | Indicates whether to invalidate the history buffers. |
| [sharpness](NVIDIA.DLSSCommandExecutionData-sharpness.md) | Specifies how sharp the frame should look as a value from 0 to 1. |
| [subrectHeight](NVIDIA.DLSSCommandExecutionData-subrectHeight.md) | The subrectangle height of input buffers to use. |
| [subrectOffsetX](NVIDIA.DLSSCommandExecutionData-subrectOffsetX.md) | The subrectangle x-axis offset of input buffers to use. |
| [subrectOffsetY](NVIDIA.DLSSCommandExecutionData-subrectOffsetY.md) | The subrectangle y-axis offset of input buffers to use. |
| [subrectWidth](NVIDIA.DLSSCommandExecutionData-subrectWidth.md) | The subrectangle width of input buffers to use. |
