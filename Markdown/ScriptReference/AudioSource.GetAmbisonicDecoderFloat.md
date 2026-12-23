---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.GetAmbisonicDecoderFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.GetAmbisonicDecoderFloat.html"
source_sha256: f4a8fef56ddef3bd11002cb3fde376ceacfeea3cc7a1e940361ddb004b31645a
---

# [AudioSource](AudioSource.md).GetAmbisonicDecoderFloat

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public bool GetAmbisonicDecoderFloat(int index,
out float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Zero-based index of user-defined parameter to be read. |
| value | Return value of the user-defined parameter that is read. |

### Returns

**bool**
True, if the parameter could be read.

### Description

Reads a user-defined parameter of a custom ambisonic decoder effect that is attached to an AudioSource.

Since this is for internal use in custom inspectors controlling custom ambisonic decoder effects implemented as native audio plugins, it is up to the decoder to perform necessary clipping on the UI and native sides through the setparameter/getparameter callbacks of the native audio plugin.
