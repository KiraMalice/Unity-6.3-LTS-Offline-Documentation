---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FFTWindow.Triangle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FFTWindow.Triangle.html"
source_sha256: 8caa0ab10bcec6e8c0362c1760e3c5392f70006d435675e8e108edc28bd801ad
---

# [FFTWindow](FFTWindow.md).Triangle

## Declaration

```csharp

```

### Description

Triangular (Bartlett) window for FFT spectrum analysis.

Window function: `W[n] = 1 - abs(2n/N - 1)`, where `n` is the sample index and `N` is the window length.  
  
Pass this value to the `window` parameter of [AudioListener.GetSpectrumData](AudioListener.GetSpectrumData.md) or [AudioSource.GetSpectrumData](AudioSource.GetSpectrumData.md). The window is applied before the FFT to reduce spectral leakage between frequency bins.  
  
The triangular window linearly tapers samples toward the edges of the block. It reduces leakage compared with [FFTWindow.Rectangular](FFTWindow.Rectangular.md) with less taper than [FFTWindow.Hanning](FFTWindow.Hanning.md) or [FFTWindow.Hamming](FFTWindow.Hamming.md). Use it as a middle ground when rectangular leakage is visible but a full raised-cosine window is not needed.  
  
Additional resources: [FFTWindow](FFTWindow.md), [FFTWindow.Rectangular](FFTWindow.Rectangular.md), [FFTWindow.Hanning](FFTWindow.Hanning.md).
