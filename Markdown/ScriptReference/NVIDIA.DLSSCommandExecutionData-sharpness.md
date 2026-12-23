---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSCommandExecutionData-sharpness.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSCommandExecutionData-sharpness.html"
source_sha256: c7096f8ea762b33fc90c98c3953bcebaaa25b6a269506e4e7daa34f43ae00056
---

# [DLSSCommandExecutionData](NVIDIA.DLSSCommandExecutionData.md).sharpness

## Declaration

```csharp
public float sharpness;
```

### Description

Specifies how sharp the frame should look as a value from 0 to 1.

To enable this feature, set the NVIDIA.DLSSFeatureFlags.DoSharpening flag in the `InitData` when you create the DLSSCommand.
