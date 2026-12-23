---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cubemap-requestedMipmapLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cubemap-requestedMipmapLevel.html"
source_sha256: e782cc8dc1a2c730ac01fa4419a244490f1f96c654dfd66f4fa597702ccac437
---

# [Cubemap](Cubemap.md).requestedMipmapLevel

## Declaration

```csharp
public int requestedMipmapLevel;
```

### Description

The mipmap level to load.

Normally, the mipmap streaming system selects which mipmap to load based on the position of all Cameras. Setting this field forces a specific mipmap to be loaded and overrides the mipmap streaming system. The mipmap level can still be modified by budgeting memory. Use the streamingMipmapsPriority property to increase the chance of a particular Texture mipmap level being selected by the mipmap streaming system.  
  
Additional resources: [ClearRequestedMipmapLevel](Cubemap.ClearRequestedMipmapLevel.md).
