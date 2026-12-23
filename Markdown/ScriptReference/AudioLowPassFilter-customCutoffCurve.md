---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioLowPassFilter-customCutoffCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioLowPassFilter-customCutoffCurve.html"
source_sha256: 82e610034b38a44a1791a73ed9bba7993b8d8876569fb5cdc20fc7d8e45c78fe
---

# [AudioLowPassFilter](AudioLowPassFilter.md).customCutoffCurve

[Switch to Manual](../Manual/class-AudioLowPassFilter.md "Go to AudioLowPassFilter Component in the Manual")

## Declaration

```csharp
public AnimationCurve customCutoffCurve;
```

### Description

Returns or sets the current custom frequency cutoff curve.

The curve will be scaled so that it is applied over [AudioSource.maxDistance](AudioSource-maxDistance.md) from the AudioSource.  
  
Note that if there is no curve set, or [AudioLowPassFilter.cutoffFrequency](AudioLowPassFilter-cutoffFrequency.md) has been set, a single key AnimationCurve will be returned corresponding to the current cutoff frequency.  
  
Setting the curve will result in the internal AnimationCurve to be rescaled to range from 0..1 for performance reasons. This means calling [AudioLowPassFilter.customCutoffCurve](AudioLowPassFilter-customCutoffCurve.md) will return a potentially different curve to what was just set.
