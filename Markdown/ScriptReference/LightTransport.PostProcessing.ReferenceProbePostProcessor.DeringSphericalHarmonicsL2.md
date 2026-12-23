---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.ReferenceProbePostProcessor.DeringSphericalHarmonicsL2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.ReferenceProbePostProcessor.DeringSphericalHarmonicsL2.html"
source_sha256: b805f020dcb68952374767a0f1da76da2b5ad92ece5f9070a5d471576e300bff
---

# [ReferenceProbePostProcessor](LightTransport.PostProcessing.ReferenceProbePostProcessor.md).DeringSphericalHarmonicsL2

## Declaration

```csharp
public bool DeringSphericalHarmonicsL2(LightTransport.IDeviceContext context,
BufferSlice<SphericalHarmonicsL2> shIn,
BufferSlice<SphericalHarmonicsL2> shOut,
int probeCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Device context. |
| shIn | Source buffer to de-ring. |
| shOut | Destination buffer where the results are written. |
| probeCount | Number of [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md) probes to de-ring. |

### Returns

**bool**
True if the operation was successfully added to the command queue on the context.

### Description

De-ring an array of [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md) probes.

Ringing is an artifact that can occur on light probes if they are subject to drastic changes in lighting. Light may overshoot and appear in the opposite end of the probe. This method can remove ringing on probes, but might reduce overall contrast.
