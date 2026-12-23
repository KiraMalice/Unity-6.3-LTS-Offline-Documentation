---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource.SetAmbisonicDecoderFloat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource.SetAmbisonicDecoderFloat.html"
source_sha256: 8496eb7070e6393881cf77fb20db3224c3b40247c7aca62a41af4973031bfecb
---

# [AudioSource](AudioSource.md).SetAmbisonicDecoderFloat

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public bool SetAmbisonicDecoderFloat(int index,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Zero-based index of user-defined parameter to be set. |
| value | New value of the user-defined parameter. |

### Returns

**bool**
True, if the parameter could be set.

### Description

Sets a user-defined parameter of a custom ambisonic decoder effect that is attached to an AudioSource.

Since this is for internal use in custom inspectors controlling custom ambisonic decoder effects implemented as native audio plugins, it is up to the decoder to perform necessary clipping on the UI and native sides through the setparameter/getparameter callbacks of the native audio plugin.
