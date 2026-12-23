---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FFTWindow.Blackman.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FFTWindow.Blackman.html"
source_sha256: 6443deaf26063f8e1eba9fc45332f660835d29b00370ee3094b76b45ec721d61
---

# [FFTWindow](FFTWindow.md).Blackman

## Declaration

```csharp

```

### Description

Blackman window for FFT spectrum analysis.

Window function: `W[n] = 0.42 - 0.5 * cos(2π * n/N) + 0.08 * cos(4π * n/N)`, where `n` is the sample index and `N` is the window length.  
  
Pass this value to the `window` parameter of [AudioListener.GetSpectrumData](AudioListener.GetSpectrumData.md) or [AudioSource.GetSpectrumData](AudioSource.GetSpectrumData.md). The window is applied before the FFT to reduce spectral leakage between frequency bins.  
  
Use the Blackman window when you need lower sidelobes than [FFTWindow.Hamming](FFTWindow.Hamming.md) or [FFTWindow.Hanning](FFTWindow.Hanning.md) and can accept a wider main lobe. For even stronger sidelobe suppression, use [FFTWindow.BlackmanHarris](FFTWindow.BlackmanHarris.md).  
  
Additional resources: [FFTWindow](FFTWindow.md), [FFTWindow.BlackmanHarris](FFTWindow.BlackmanHarris.md), [FFTWindow.Hamming](FFTWindow.Hamming.md).
