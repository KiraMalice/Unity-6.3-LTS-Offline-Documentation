---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FFTWindow.Hamming.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FFTWindow.Hamming.html"
source_sha256: 1c9f00c53a28e191945b08a92a9b65cab7e5000cb7992fad0e01b1bfcd588ff5
---

# [FFTWindow](FFTWindow.md).Hamming

## Declaration

```csharp

```

### Description

Hamming window for FFT spectrum analysis.

Window function: `W[n] = 0.54 - 0.46 * cos(2π * n/N)`, where `n` is the sample index and `N` is the window length.  
  
Pass this value to the `window` parameter of [AudioListener.GetSpectrumData](AudioListener.GetSpectrumData.md) or [AudioSource.GetSpectrumData](AudioSource.GetSpectrumData.md). The window is applied before the FFT to reduce spectral leakage between frequency bins.  
  
The Hamming window is a general-purpose choice when [FFTWindow.Rectangular](FFTWindow.Rectangular.md) shows too much leakage and tighter sidelobe control from [FFTWindow.Blackman](FFTWindow.Blackman.md) or [FFTWindow.BlackmanHarris](FFTWindow.BlackmanHarris.md) is not required. It is similar to [FFTWindow.Hanning](FFTWindow.Hanning.md) but uses different coefficients, which affects the balance between frequency resolution and sidelobe levels.  
  
Additional resources: [FFTWindow](FFTWindow.md), [FFTWindow.Hanning](FFTWindow.Hanning.md).
