---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.IProbePostProcessor.ConvolveRadianceToIrradiance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.IProbePostProcessor.ConvolveRadianceToIrradiance.html"
source_sha256: 658ab1ae187af60aad5b663c9b85efa64340ccfcee431a9e47cd78ceeb41cc1b
---

# [IProbePostProcessor](LightTransport.PostProcessing.IProbePostProcessor.md).ConvolveRadianceToIrradiance

## Declaration

```csharp
public bool ConvolveRadianceToIrradiance(LightTransport.IDeviceContext context,
BufferSlice<SphericalHarmonicsL2> radianceIn,
BufferSlice<SphericalHarmonicsL2> irradianceOut,
int probeCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Device context. |
| radianceIn | Source buffer of spherical radiance encoded as [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md). |
| irradianceOut | Destination buffer of the convolved spherical irradiance encoded as SphericalHarmonicsL2. |
| probeCount | Number of SphericalHarmonicsL2 probes to convolve. |

### Returns

**bool**
True if the operation was successfully added to the command queue on the context.

### Description

Convolve radiance to irradiance.

Convolve spherical radiance to irradiance on an array of [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md).
