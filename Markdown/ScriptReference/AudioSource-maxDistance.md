---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-maxDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-maxDistance.html"
source_sha256: a6fb6add812eb83b22f0d635dabfa9d8dd8cf64bad5260d71c953ede605eb0b7
---

# [AudioSource](AudioSource.md).maxDistance

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public float maxDistance;
```

### Description

The distance where sound either becomes inaudible or stops attenuation, depending on the rolloff mode.

[AudioRolloffMode.Linear](AudioRolloffMode.Linear.md): For the linear rolloff mode, the `maxDistance` is the point where the volume reaches zero and the sound becomes inaudible.   
  
[AudioRolloffMode.Custom](AudioRolloffMode.Custom.md): For the custom rolloff mode, the `maxDistance` sets the distance bounds of the curve. Any distance beyond holds the last available value.  
  
[AudioRolloffMode.Logarithmic](AudioRolloffMode.Logarithmic.md): For the logarithmic rolloff mode, the audio source ignores this setting. The sound will continue to attenuate with distance indefinitely.
