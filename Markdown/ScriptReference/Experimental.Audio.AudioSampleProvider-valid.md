---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Audio.AudioSampleProvider-valid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Audio.AudioSampleProvider-valid.html"
source_sha256: cedb6e52f314a9e6d46075c4b9cfea76d82bc379e54260866455b3a40ac2e4d5
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [AudioSampleProvider](Experimental.Audio.AudioSampleProvider.md).valid

## Declaration

```csharp
public bool valid;
```

### Description

True if the object is valid.

The object becomes invalid when its owner (see [AudioSampleProvider.owner](Experimental.Audio.AudioSampleProvider-owner.md) releases it. However, the provider cannot be destroyed while a call is ongoing so there will be no race condition during destruction.  
  
A [VideoPlayer](Video.VideoPlayer.md) releases all its providers when playback is stopped.
