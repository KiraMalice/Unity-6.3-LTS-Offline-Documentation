---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FFTWindow.BlackmanHarris.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FFTWindow.BlackmanHarris.html"
source_sha256: bd881c2c133b5717d0447d2a7ec976c3777f4f8b90386c41860438533bc5b74e
---

# [FFTWindow](FFTWindow.md).BlackmanHarris

## Declaration

```csharp

```

### Description

Blackman-Harris window for FFT spectrum analysis.

Window function: `W[n] = 0.35875 - 0.48829 * cos(2π * n/N) + 0.14128 * cos(4π * n/N) - 0.01168 * cos(6π * n/N)`, where `n` is the sample index and `N` is the window length.  
  
Pass this value to the `window` parameter of [AudioListener.GetSpectrumData](AudioListener.GetSpectrumData.md) or [AudioSource.GetSpectrumData](AudioSource.GetSpectrumData.md). The window is applied before the FFT to reduce spectral leakage between frequency bins.  
  
The Blackman-Harris window provides the strongest sidelobe suppression in this enum. Choose it when peaks must be well isolated and leakage from [FFTWindow.Blackman](FFTWindow.Blackman.md) is still too high. Expect the widest main lobe and the lowest frequency resolution of the listed windows.  
  
Additional resources: [FFTWindow](FFTWindow.md), [FFTWindow.Blackman](FFTWindow.Blackman.md).
