---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.GraphicsDevice.IsFeatureAvailable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.GraphicsDevice.IsFeatureAvailable.html"
source_sha256: 211b2a7d75b6ccbe8aae6d251669a0dbf68d585580e668891adf4f90c1580913
---

# [GraphicsDevice](NVIDIA.GraphicsDevice.md).IsFeatureAvailable

## Declaration

```csharp
public bool IsFeatureAvailable(NVIDIA.GraphicsDeviceFeature featureID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| featureID | The Feature enum value that represents the feature to check support for. |

### Returns

**bool**
Returns true if the graphics card supports the feature. Otherwise, returns false.

### Description

Checks if the current NVIDIA graphics card supports the feature you specify using the [GraphicsDeviceFeature](NVIDIA.GraphicsDeviceFeature.md) enum.
