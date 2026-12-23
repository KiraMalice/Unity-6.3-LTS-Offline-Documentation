---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.GetCustomCurve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.GetCustomCurve.html"
source_sha256: 25a04dde157612ebb01013ae1ef1233108c2effd725c2c9ec69c84e8fb79da3f
---

# [AudioSource](AudioSource.md).GetCustomCurve

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public AnimationCurve GetCustomCurve(AudioSourceCurveType type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The curve type to get. |

### Returns

**AnimationCurve**
The custom AnimationCurve corresponding to the given curve type.

### Description

Get the current custom curve for the given AudioSourceCurveType.

Note that if there is no curve set, or the corresponding curve type value setter has been set, a single key AnimationCurve will be returned corresponding to the current value.
