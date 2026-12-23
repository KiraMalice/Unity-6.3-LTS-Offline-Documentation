---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.RadeonRaysProbePostProcessor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.RadeonRaysProbePostProcessor.html"
source_sha256: fc45eed933d9b1e990de54bbb5f847fb80adda910c4f0e7718ebad182bd2087c
---

# RadeonRaysProbePostProcessor

class in
UnityEngine.LightTransport.PostProcessing

  

Implements interfaces:[IProbePostProcessor](LightTransport.PostProcessing.IProbePostProcessor.md)

## Declaration

```csharp

```

### Description

RadeonRaysProbePostProcessor is a post processor for light probes. It provides common operations for light probes encoded as [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md). Operations include radiance to irradiance conversion, conversion to the format expected by Unity for rendering (refer to [IProbePostProcessor.ConvertToUnityFormat](LightTransport.PostProcessing.IProbePostProcessor.ConvertToUnityFormat.md)), addition, and scaling.

The [RadeonRaysProbePostProcessor](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.md) implements the [IProbePostProcessor](LightTransport.PostProcessing.IProbePostProcessor.md) interface. It is using the OpenCL 1.2 API for compute.

### Constructors

| Constructor | Description |
| --- | --- |
| [RadeonRaysProbePostProcessor](LightTransport.PostProcessing.RadeonRaysProbePostProcessor-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddSphericalHarmonicsL2](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.AddSphericalHarmonicsL2.md) | Perform the sum of two arrays of SphericalHarmonicsL2. |
| [ConvertToUnityFormat](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.ConvertToUnityFormat.md) | Converts light probes encoded as SphericalHarmonicsL2 to the format expected by the Unity renderer. |
| [ConvolveRadianceToIrradiance](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.ConvolveRadianceToIrradiance.md) | Convolve radiance to irradiance. |
| [DeringSphericalHarmonicsL2](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.DeringSphericalHarmonicsL2.md) | De-ring an array of SphericalHarmonicsL2 probes. |
| [Dispose](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.Dispose.md) | Disposes the post processor. |
| [Initialize](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.Initialize.md) | Initialize the RadeonRaysProbePostProcessor. |
| [ScaleSphericalHarmonicsL2](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.ScaleSphericalHarmonicsL2.md) | Scale an array of SphericalHarmonicsL2 probes elementwise. |
| [WindowSphericalHarmonicsL2](LightTransport.PostProcessing.RadeonRaysProbePostProcessor.WindowSphericalHarmonicsL2.md) | Apply a windowing operation on an array of SphericalHarmonicsL2 probes. |
