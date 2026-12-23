---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cubemap.ClearRequestedMipmapLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cubemap.ClearRequestedMipmapLevel.html"
source_sha256: 18db22a5e1d878bed104a063968ba7bd1a944ba84f8a3eba7874e2e02cddc9be
---

# [Cubemap](Cubemap.md).ClearRequestedMipmapLevel

## Declaration

```csharp
public void ClearRequestedMipmapLevel();
```

### Description

Resets the requestedMipmapLevel field.

Resetting the requestedMipmapLevel allows the mipmap streaming system to start choosing which mipmap should be loaded based on the position of cameras.
