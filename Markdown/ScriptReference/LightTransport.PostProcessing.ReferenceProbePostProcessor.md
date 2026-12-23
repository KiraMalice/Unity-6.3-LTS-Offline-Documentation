---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.ReferenceProbePostProcessor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.ReferenceProbePostProcessor.html"
source_sha256: 0db032df105e7a6034d3e62881d1fa4bfc9052b73c1e29894d425373feb85a97
---

# ReferenceProbePostProcessor

class in
UnityEngine.LightTransport.PostProcessing

  

Implements interfaces:[IProbePostProcessor](LightTransport.PostProcessing.IProbePostProcessor.md)

## Declaration

```csharp

```

### Description

ReferenceProbePostProcessor is a post processor for light probes. The ReferenceProbePostProcessor implements the [IProbePostProcessor](LightTransport.PostProcessing.IProbePostProcessor.md) interface.

The implementation favors correctness and simplicity over performance. It runs on CPU without multithreading, asynchronous execution or any other optimizations. The class is meant for debugging and is not intended for production use.

### Constructors

| Constructor | Description |
| --- | --- |
| [ReferenceProbePostProcessor](LightTransport.PostProcessing.ReferenceProbePostProcessor-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddSphericalHarmonicsL2](LightTransport.PostProcessing.ReferenceProbePostProcessor.AddSphericalHarmonicsL2.md) | Perform the sum of two arrays of SphericalHarmonicsL2. |
| [ConvertToUnityFormat](LightTransport.PostProcessing.ReferenceProbePostProcessor.ConvertToUnityFormat.md) | Converts light probes encoded as SphericalHarmonicsL2 to the format expected by the Unity renderer. |
| [ConvolveRadianceToIrradiance](LightTransport.PostProcessing.ReferenceProbePostProcessor.ConvolveRadianceToIrradiance.md) | Convolve radiance to irradiance. |
| [DeringSphericalHarmonicsL2](LightTransport.PostProcessing.ReferenceProbePostProcessor.DeringSphericalHarmonicsL2.md) | De-ring an array of SphericalHarmonicsL2 probes. |
| [Dispose](LightTransport.PostProcessing.ReferenceProbePostProcessor.Dispose.md) | Disposes the post processor. |
| [Initialize](LightTransport.PostProcessing.ReferenceProbePostProcessor.Initialize.md) | Initialize the ReferenceProbePostProcessor. |
| [ScaleSphericalHarmonicsL2](LightTransport.PostProcessing.ReferenceProbePostProcessor.ScaleSphericalHarmonicsL2.md) | Scale an array of SphericalHarmonicsL2 probes. |
| [WindowSphericalHarmonicsL2](LightTransport.PostProcessing.ReferenceProbePostProcessor.WindowSphericalHarmonicsL2.md) | Apply a windowing operation on an array of SphericalHarmonicsL2 probes. |
