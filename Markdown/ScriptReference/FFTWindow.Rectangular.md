---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FFTWindow.Rectangular.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FFTWindow.Rectangular.html"
source_sha256: fae3bc1a1bdf509c970350880d333db43b4c0296228e6212fa09e025742c5e6d
---

# [FFTWindow](FFTWindow.md).Rectangular

## Declaration

```csharp

```

### Description

Rectangular (no) window for FFT spectrum analysis.

Window function: `W[n] = 1.0` (no tapering), where `n` is the sample index and `N` is the window length.  
  
Pass this value to the `window` parameter of [AudioListener.GetSpectrumData](AudioListener.GetSpectrumData.md) or [AudioSource.GetSpectrumData](AudioSource.GetSpectrumData.md). Unity still applies this unity window before the FFT.  
  
The rectangular window preserves the full sample block and gives the narrowest effective main lobe, but it has the most spectral leakage. Use it for quick visualization or when neighboring bins bleeding into each other is acceptable. For analysis where peaks must be distinct, prefer [FFTWindow.Hamming](FFTWindow.Hamming.md), [FFTWindow.Hanning](FFTWindow.Hanning.md), or a Blackman-family window.  
  
Additional resources: [FFTWindow](FFTWindow.md), [FFTWindow.Hamming](FFTWindow.Hamming.md).
