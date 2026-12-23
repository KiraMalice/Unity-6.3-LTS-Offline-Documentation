---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioFormat-bufferFrameCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioFormat-bufferFrameCount.html"
source_sha256: 87295a466da0afa12f8bf57ac2d9003fbe6d7eb12107778ee0b3bee1b79c9d0f
---

# [AudioFormat](Audio.AudioFormat.md).bufferFrameCount

## Declaration

```csharp
public int bufferFrameCount;
```

### Description

The number of audio frames processed in each audio callback.

Depending on the context within the [AudioFormat](Audio.AudioFormat.md) is used, this value specifies either the exact number of frames
or the maximum number of frames in the ChannelBuffer passed to processing callbacks.
  
  
Additional resources: [AudioConfiguration.dspBufferSize](AudioConfiguration-dspBufferSize.md)
