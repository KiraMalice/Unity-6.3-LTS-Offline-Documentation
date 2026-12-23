---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer.Stop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer.Stop.html"
source_sha256: eb1bbb3274fb2bb7dbfdde233896d71fd654385abe04dc01e8d10fc273f40d9e
---

# [VideoPlayer](Video.VideoPlayer.md).Stop

## Declaration

```csharp
public void Stop();
```

### Description

Stops the playback and sets the current time to 0.

This also destroys all internal resources such as textures or buffered content. After calling /Stop()/, [VideoPlayer.isPrepared](Video.VideoPlayer-isPrepared.md) becomes `false`.
