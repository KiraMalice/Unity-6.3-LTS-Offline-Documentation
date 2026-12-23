---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.SetCustomCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.SetCustomCurve.html"
source_sha256: b3f5f0e239e1bb5cd585dc5f1bdf92366e2eb12ee1f72425668b04becb97ba32
---

# [AudioSource](AudioSource.md).SetCustomCurve

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public void SetCustomCurve(AudioSourceCurveType type,
AnimationCurve curve);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The curve type that should be set. |
| curve | The curve that should be applied to the given curve type. |

### Description

Set the custom curve for the given AudioSourceCurveType.

The curve will be scaled so that it is applied over [AudioSource.maxDistance](AudioSource-maxDistance.md) from the AudioSource.  
  
Note that the internal AnimationCurve to be rescaled to range from 0..1 for performance reasons. This means calling [AudioSource.GetCustomCurve](AudioSource.GetCustomCurve.md) will return a potentially different curve to what was just set.
