---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FFTWindow.Hanning.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FFTWindow.Hanning.html"
source_sha256: 2f5d5b0e1b809018890af66ef3b14a752b9ace2c73f555e56f5353bf637308e5
---

# [FFTWindow](FFTWindow.md).Hanning

## Declaration

```csharp

```

### Description

Hanning (Hann) window for FFT spectrum analysis.

Window function: `W[n] = 0.5 * (1.0 - cos(2π * n/N))`, where `n` is the sample index and `N` is the window length. This is also known as the Hann window.  
  
Pass this value to the `window` parameter of [AudioListener.GetSpectrumData](AudioListener.GetSpectrumData.md) or [AudioSource.GetSpectrumData](AudioSource.GetSpectrumData.md). The window is applied before the FFT to reduce spectral leakage between frequency bins.  
  
The Hanning window is a common general-purpose raised-cosine window, similar to [FFTWindow.Hamming](FFTWindow.Hamming.md). Use Hanning when you want smooth tapering at the block edges; compare with Hamming if you need slightly different sidelobe behavior. For stronger leakage control, use [FFTWindow.Blackman](FFTWindow.Blackman.md) or [FFTWindow.BlackmanHarris](FFTWindow.BlackmanHarris.md).  
  
Additional resources: [FFTWindow](FFTWindow.md), [FFTWindow.Hamming](FFTWindow.Hamming.md).
