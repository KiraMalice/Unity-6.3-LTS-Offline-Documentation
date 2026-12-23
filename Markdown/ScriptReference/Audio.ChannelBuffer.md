---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ChannelBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ChannelBuffer.html"
source_sha256: f2d23384de3c52b20c07bd8050db4b350e4388d55b77ea53a97d99e73df87c8a
---

**Removed**

# ChannelBuffer

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

## Declaration

```csharp
Obsolete
```

### Description

Represents a multi-channel audio buffer, allowing channel/frame-based access to the audio samples.

A ChannelBuffer provides a uniform interface for audio processing code regardless of how the samples are stored, internally.
When using such a buffer together with Unity APIs, Unity will interpret the buffer layout as get/set through the indexer.
