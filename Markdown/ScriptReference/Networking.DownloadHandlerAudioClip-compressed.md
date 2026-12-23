---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Networking.DownloadHandlerAudioClip-compressed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Networking.DownloadHandlerAudioClip-compressed.html"
source_sha256: ca792caf70ad701dfc03d45da2bc1a7e6dfb2b83aceefbe0645d8026db39a4f3
---

# [DownloadHandlerAudioClip](Networking.DownloadHandlerAudioClip.md).compressed

## Declaration

```csharp
public bool compressed;
```

### Description

Create [AudioClip](AudioClip.md) that is compressed in memory.  
  
*Note:* When streamAudio is true, it supersedes compression, and the download handler creates an AudioClip similar to an imported clip with the loadType [AudioClipLoadType.Streaming](AudioClipLoadType.Streaming.md).

See [AudioClipLoadType.CompressedInMemory](AudioClipLoadType.CompressedInMemory.md).
