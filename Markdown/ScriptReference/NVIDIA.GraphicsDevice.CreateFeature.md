---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.GraphicsDevice.CreateFeature.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.GraphicsDevice.CreateFeature.html"
source_sha256: de894f9cf4465cebea4c2371d56beac238b3a826878d510d63521ed3c1416d75
---

# [GraphicsDevice](NVIDIA.GraphicsDevice.md).CreateFeature

## Declaration

```csharp
public NVIDIA.DLSSContext CreateFeature(Rendering.CommandBuffer cmd,
ref NVIDIA.DLSSCommandInitializationData initSettings);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cmd | The rendering command buffer to record commands into. This call does not execute the command buffer, you must execute the command buffer yourself at any time after this call. |
| initSettings | Initial settings structure for the specific feature. |

### Returns

**DLSSContext**
Returns a Deep Learning Super Sampling (DLSS) context object.

### Description

Creates a specific NVIDIA feature.

`initSettings` must belong to the feature you want to create. A usual use case is to call this function once per view you want to apply the feature too. For example, if your application uses two screens, call this function for each screen respectively. When the application no longer requires the feature (for example a view is destroyed), the application must call [GraphicsDevice.DestroyFeature](NVIDIA.GraphicsDevice.DestroyFeature.md) to recover the allocated memory.
