---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.ReferenceProbePostProcessor.ScaleSphericalHarmonicsL2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.ReferenceProbePostProcessor.ScaleSphericalHarmonicsL2.html"
source_sha256: 176588d48d44b02c3f9d67903777cd369b1261769a1c946f92f346e0fd4e47a5
---

# [ReferenceProbePostProcessor](LightTransport.PostProcessing.ReferenceProbePostProcessor.md).ScaleSphericalHarmonicsL2

## Declaration

```csharp
public bool ScaleSphericalHarmonicsL2(LightTransport.IDeviceContext context,
BufferSlice<SphericalHarmonicsL2> shIn,
BufferSlice<SphericalHarmonicsL2> shOut,
int probeCount,
float scale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Device context. |
| shIn | Source buffer of SphericalHarmonicsL2 probes to scale. |
| shOut | Destination buffer where the scaled SphericalHarmonicsL2 probes are written. |
| probeCount | Number of SphericalHarmonicsL2 probes to scale. |
| scale | Scaling factor. |

### Returns

**bool**
True if the operation was successfully added to the command queue on the context.

### Description

Scale an array of [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md) probes.

shOut = shIn \* scale.
