---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioSource-isVirtual.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioSource-isVirtual.html"
source_sha256: e129bde1db96e664758283a365c785da8085c2f747d49bb3f4dc40971b62155f
---

# [AudioSource](AudioSource.md).isVirtual

[Switch to Manual](../Manual/class-AudioSource.md "Go to AudioSource Component in the Manual")

## Declaration

```csharp
public bool isVirtual;
```

### Description

True if all sounds played by the AudioSource, such as main sound started by Play() or playOnAwake, and one-shots are culled by the audio system.

A sound is culled when its resulting volume is lower than the volumes of the N loudest voices, where N is the number of maximum audible sounds specified in the audio Project Settings or via [AudioConfiguration](AudioConfiguration.md).
