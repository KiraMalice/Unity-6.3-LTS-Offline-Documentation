---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.RadeonRaysProbePostProcessor.ConvertToUnityFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.RadeonRaysProbePostProcessor.ConvertToUnityFormat.html"
source_sha256: efecc45c2d4beb34b977adbc252719067adc639038aee4ecd2b76db175740b54
---

# [RadeonRaysProbePostProcessor](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.md).ConvertToUnityFormat

## Declaration

```csharp
public bool ConvertToUnityFormat(LightTransport.IDeviceContext context,
BufferSlice<SphericalHarmonicsL2> irradianceIn,
BufferSlice<SphericalHarmonicsL2> irradianceOut,
int probeCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Device context. |
| irradianceIn | Buffer containing input irradiance. |
| irradianceOut | Output buffer containing the irradiance array after the conversion to the format compatible with a Unity renderer. |
| probeCount | Number of SphericalHarmonicsL2 probes to convert. |

### Returns

**bool**
True if the operation was successfully added to the command queue on the context.

### Description

Converts light probes encoded as [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md) to the format expected by the Unity renderer.

The irradiance [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md) light probes must satisfy the following conditions when used with a Unity renderer:

1. For L0 and L1, the coefficients must have the SH standard normalization terms folded into them (to avoid doing this multiplication in a shader).
2. The coefficients must be divided by Pi (π) for compatibility reasons.
3. L1 must be ordered as yzx (rather than xyz). The order is flipped back right before rendering in the GetShaderConstantsFromNormalizedSH function, before the [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md) probes are passed to a shader.
