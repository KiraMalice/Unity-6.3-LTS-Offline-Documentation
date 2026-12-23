---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightTransport.PostProcessing.IProbePostProcessor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightTransport.PostProcessing.IProbePostProcessor.html"
source_sha256: d22e4e9c5f366f81fd7372efe2f4da04884599a34deb463875f50b0e11acc9a9
---

# IProbePostProcessor

interface in
UnityEngine.LightTransport.PostProcessing

## Declaration

```csharp

```

### Description

Interface for light probe post processing.

The interface provides common operations for light probes encoded as [SphericalHarmonicsL2](Rendering.SphericalHarmonicsL2.md). Operations include radiance to irradiance conversion, conversion to the format expected by Unity for rendering (refer to [IProbePostProcessor.ConvertToUnityFormat](LightTransport.PostProcessing.IProbePostProcessor.ConvertToUnityFormat.md)), addition, and scaling.

### Public Methods

| Method | Description |
| --- | --- |
| [AddSphericalHarmonicsL2](LightTransport.PostProcessing.IProbePostProcessor.AddSphericalHarmonicsL2.md) | Perform the sum of two arrays of SphericalHarmonicsL2. |
| [ConvertToUnityFormat](LightTransport.PostProcessing.IProbePostProcessor.ConvertToUnityFormat.md) | Converts light probes encoded as SphericalHarmonicsL2 to the format expected by the Unity renderer. |
| [ConvolveRadianceToIrradiance](LightTransport.PostProcessing.IProbePostProcessor.ConvolveRadianceToIrradiance.md) | Convolve radiance to irradiance. |
| [DeringSphericalHarmonicsL2](LightTransport.PostProcessing.IProbePostProcessor.DeringSphericalHarmonicsL2.md) | De-ring an array of SphericalHarmonicsL2 probes. |
| [Initialize](LightTransport.PostProcessing.IProbePostProcessor.Initialize.md) | Initialize the IProbePostProcessor. |
| [ScaleSphericalHarmonicsL2](LightTransport.PostProcessing.IProbePostProcessor.ScaleSphericalHarmonicsL2.md) | Scale an array of SphericalHarmonicsL2 probes elementwise. |
| [WindowSphericalHarmonicsL2](LightTransport.PostProcessing.IProbePostProcessor.WindowSphericalHarmonicsL2.md) | Apply a windowing operation on an array of SphericalHarmonicsL2 probes. |
