---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/FFTWindow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/FFTWindow.html"
source_sha256: 9b58cb358ce5f3807798d0c37783f2d56ff49e33620f9369562b42f79a20ede6
---

# FFTWindow

enumeration

## Declaration

```csharp

```

### Description

Window functions for FFT spectrum analysis.

Pass a value from this enum to the `window` parameter of [AudioListener.GetSpectrumData](AudioListener.GetSpectrumData.md) or [AudioSource.GetSpectrumData](AudioSource.GetSpectrumData.md). Unity applies the window to the time-domain samples before the FFT to reduce spectral leakage (energy spreading from one frequency bin into neighboring bins).  
  
Stronger windows taper the signal more at the edges of the analysis block, which typically lowers sidelobe leakage but widens the effective main lobe and can reduce frequency resolution. A more complex window can also be less efficient. For background on the tradeoff, see the notes on [AudioSource.GetSpectrumData](AudioSource.GetSpectrumData.md).  
  
Typical choices:

- [FFTWindow.Rectangular](FFTWindow.Rectangular.md) — sharpest bins, most leakage; useful for quick checks or when leakage is acceptable.
- [FFTWindow.Triangle](FFTWindow.Triangle.md) — light tapering; a step between rectangular and raised-cosine windows.
- [FFTWindow.Hamming](FFTWindow.Hamming.md) or [FFTWindow.Hanning](FFTWindow.Hanning.md) — common general-purpose raised-cosine windows.
- [FFTWindow.Blackman](FFTWindow.Blackman.md) or [FFTWindow.BlackmanHarris](FFTWindow.BlackmanHarris.md) — stronger sidelobe suppression when you need cleaner peaks at the cost of wider bins.

Additional resources: [AudioListener.GetSpectrumData](AudioListener.GetSpectrumData.md), [AudioSource.GetSpectrumData](AudioSource.GetSpectrumData.md).

### Properties

| Property | Description |
| --- | --- |
| [Rectangular](FFTWindow.Rectangular.md) | Rectangular (no) window for FFT spectrum analysis. |
| [Triangle](FFTWindow.Triangle.md) | Triangular (Bartlett) window for FFT spectrum analysis. |
| [Hamming](FFTWindow.Hamming.md) | Hamming window for FFT spectrum analysis. |
| [Hanning](FFTWindow.Hanning.md) | Hanning (Hann) window for FFT spectrum analysis. |
| [Blackman](FFTWindow.Blackman.md) | Blackman window for FFT spectrum analysis. |
| [BlackmanHarris](FFTWindow.BlackmanHarris.md) | Blackman-Harris window for FFT spectrum analysis. |
