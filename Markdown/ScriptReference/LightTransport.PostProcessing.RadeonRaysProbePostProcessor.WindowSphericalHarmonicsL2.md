---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.RadeonRaysProbePostProcessor.WindowSphericalHarmonicsL2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.RadeonRaysProbePostProcessor.WindowSphericalHarmonicsL2.html"
source_sha256: af1b0426dd59bcc99fa15e2767c49915e4fc5639b2ff4a4228d955f29baef0fe
---

# [RadeonRaysProbePostProcessor](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.md).WindowSphericalHarmonicsL2

## Declaration

```csharp
public bool WindowSphericalHarmonicsL2(LightTransport.IDeviceContext context,
BufferSlice<SphericalHarmonicsL2> shIn,
BufferSlice<SphericalHarmonicsL2> shOut,
int probeCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Device context. |
| shIn | Source buffer of irradiance light probes encoded as SphericalHarmonicsL2. |
| shOut | Destination buffer of the windowed spherical irradiance encoded as SphericalHarmonicsL2. |
| probeCount | Number of SphericalHarmonicsL2 probes to window. |

### Returns

**bool**
True if the operation was successfully added to the command queue on the context.

### Description

Apply a windowing operation on an array of [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md) probes.

Ringing is an artifact that can occur on light probes if they are subject to drastic changes in lighting. Light may overshoot and appear in the opposite end of the probe. This method is useful to reduce the artifact and its suggested use is to apply it on the direct part of the lighting before combining it with the indirect contribution.
