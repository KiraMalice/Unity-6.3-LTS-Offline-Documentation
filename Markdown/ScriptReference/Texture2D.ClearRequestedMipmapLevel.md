---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D.ClearRequestedMipmapLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D.ClearRequestedMipmapLevel.html"
source_sha256: 23b2d64836b4542a8b0491f07a05855ad76ffb8b8c3b617acdc8b8590aede4cf
---

# [Texture2D](Texture2D.md).ClearRequestedMipmapLevel

## Declaration

```csharp
public void ClearRequestedMipmapLevel();
```

### Description

Resets the requestedMipmapLevel field.

Resetting the [requestedMipmapLevel](Texture2D-requestedMipmapLevel.md) allows the mipmap streaming system to start choosing which mipmap should be loaded based on the position of cameras.
