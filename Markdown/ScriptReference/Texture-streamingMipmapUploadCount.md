---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-streamingMipmapUploadCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-streamingMipmapUploadCount.html"
source_sha256: 91ee0af830db5af87864f0839de5b5753f2b8b56af2772f9f33cdb66c09ad7c9
---

# [Texture](Texture.md).streamingMipmapUploadCount

## Declaration

```csharp
public static ulong streamingMipmapUploadCount;
```

### Description

How many times has a Texture been uploaded due to Texture mipmap streaming.

Each time the streaming system decides that a different mipmap level should be loaded for a Texture, a new read and upload is scheduled. This counts how many uploads has happened since the game started running.
