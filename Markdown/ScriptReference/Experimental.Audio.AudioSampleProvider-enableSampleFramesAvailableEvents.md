---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider-enableSampleFramesAvailableEvents.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider-enableSampleFramesAvailableEvents.html"
source_sha256: ab9be8f7d30162a84fbde3806bfacac9835ca6d7cc6ac4927cfd7ea68c3aacef
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).enableSampleFramesAvailableEvents

## Declaration

```csharp
public bool enableSampleFramesAvailableEvents;
```

### Description

Enables the [AudioSampleProvider.sampleFramesAvailable](Experimental.Audio.AudioSampleProvider-sampleFramesAvailable.md) events.

Depending on how often audio sample frames are drained, the sampleFramesAvailable events may be produced at a high rate. Producing these events may cause a unwanted overhead even if they are not monitored, so they can be disabled.  
  
When sample frames are consumed from a native plug-in, consider using the associated native event handler set via Experimental.Audio.AudioSampleProvider.SetSampleFramesAvailableNativeEventHandler.
