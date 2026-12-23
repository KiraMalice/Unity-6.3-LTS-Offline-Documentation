---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.IProbePostProcessor.AddSphericalHarmonicsL2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.IProbePostProcessor.AddSphericalHarmonicsL2.html"
source_sha256: 7982fd80cd1b9d081c2fc87b8fe6fdfec668583d42309fc6f7c80d52121c0dd1
---

# [IProbePostProcessor](LightTransport.PostProcessing.IProbePostProcessor.md).AddSphericalHarmonicsL2

## Declaration

```csharp
public bool AddSphericalHarmonicsL2(LightTransport.IDeviceContext context,
BufferSlice<SphericalHarmonicsL2> A,
BufferSlice<SphericalHarmonicsL2> B,
BufferSlice<SphericalHarmonicsL2> sum,
int probeCount);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Device context. |
| A | Source buffer A. |
| B | Source buffer B. |
| sum | Destination buffer where the sum of A and B is written. |
| probeCount | Number of SphericalHarmonicsL2 probes to add. |

### Returns

**bool**
True if the operation is successfully added to the command queue in the context.

### Description

Perform the sum of two arrays of [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md).

Sum = A + B. Each element from source buffer A is added to the corresponding element from source buffer B. The result is written into the destination buffer 'sum'.
