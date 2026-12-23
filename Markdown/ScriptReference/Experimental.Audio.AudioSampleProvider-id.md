---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider-id.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider-id.html"
source_sha256: a93580c08b0d9729e0e9ababd39938221a1078ce6ec7becb8782088ba741f1df
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).id

## Declaration

```csharp
public uint id;
```

### Description

Unique identifier for this instance.

This is the id that is expected when invoking the native function pointer Experimental.Audio.AudioAudioSampleProvider.consumeSampleFramesNativeFunction. This is also the id that is passed in to the native event handlers of type [SampleFramesEventNativeFunction](Experimental.Audio.AudioSampleProvider.SampleFramesEventNativeFunction.md).  
  
Identifiers are not recycled throuhout the application' lifetime.
