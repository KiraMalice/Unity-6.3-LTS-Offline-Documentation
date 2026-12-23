---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.RadeonRaysProbePostProcessor.AddSphericalHarmonicsL2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.RadeonRaysProbePostProcessor.AddSphericalHarmonicsL2.html"
source_sha256: bfca7670fdc82c403985e8508da68e23b67c3df5489a498395d97ca3f96cb40e
---

# [RadeonRaysProbePostProcessor](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.md).AddSphericalHarmonicsL2

## Declaration

```csharp
public bool AddSphericalHarmonicsL2(LightTransport.IDeviceContext context,
BufferSlice<SphericalHarmonicsL2> a,
BufferSlice<SphericalHarmonicsL2> b,
BufferSlice<SphericalHarmonicsL2> sum,
int probeCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Device context. |
| sum | Destination buffer where the sum of A and B is written. |
| probeCount | Number of SphericalHarmonicsL2 probes to add. |
| a | Source buffer A. |
| b | Source buffer B. |

### Returns

**bool**
True if the operation is successfully added to the command queue in the context.

### Description

Perform the sum of two arrays of [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md).

Sum = A + B. Each element from source buffer A is added to the corresponding element from source buffer B. The result is written into the destination buffer 'sum'.
