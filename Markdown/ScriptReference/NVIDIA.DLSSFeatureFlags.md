---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSFeatureFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSFeatureFlags.html"
source_sha256: f0de057ad3b5905141df139261eaebe6a01aea9130a2e5b04339fc3f38d8d9e0
---

# DLSSFeatureFlags

enumeration

## Declaration

```csharp

```

### Description

Options that represent subfeatures of DLSS.

### Properties

| Property | Description |
| --- | --- |
| [None](NVIDIA.DLSSFeatureFlags.None.md) | Disables every subfeature. |
| [IsHDR](NVIDIA.DLSSFeatureFlags.IsHDR.md) | Indicates whether the input buffer uses high dynamic range. If set, the input buffer is raw luminance, if not set, the input buffer is normalized color. |
| [MVLowRes](NVIDIA.DLSSFeatureFlags.MVLowRes.md) | Indicates whether the input motion vector buffer is a lower resolution than the output. If set, you must specify DLSSCommandExecutionData.mvScaleX and DLSSCommandExecutionData.mvScaleY. |
| [MVJittered](NVIDIA.DLSSFeatureFlags.MVJittered.md) | Indicates whether the input motion vector buffer is jittered or not. If set, you must specify DLSSCommandExecutionData.jitterOffsetX and DLSSCommandExecutionData.jitterOffsetY. |
| [DepthInverted](NVIDIA.DLSSFeatureFlags.DepthInverted.md) | Indicates whether or not to invert the depth buffer. |
| [AutoExposure](NVIDIA.DLSSFeatureFlags.AutoExposure.md) | Indicates whether or not to use the auto exposure for missing exposure input. |
