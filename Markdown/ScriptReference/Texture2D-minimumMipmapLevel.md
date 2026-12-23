---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture2D-minimumMipmapLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture2D-minimumMipmapLevel.html"
source_sha256: b59b4716eef4e4cd9ea2db8d7ba38b6e2f5610eafdc8593e7e1a45c7802073bd
---

# [Texture2D](Texture2D.md).minimumMipmapLevel

## Declaration

```csharp
public int minimumMipmapLevel;
```

### Description

Restricts the mipmap streaming system to a minimum mip level for this Texture.

When this field is not set, the mipmap streaming system selects which mipmap to load based on the position of all Cameras. Setting this field limits the loaded mipmap level and Unity only uses the calculated mipmap streaming system value when it is larger than the minimum level selected. The mipmap level can still be modified by budgeting memory. Use the [streamingMipmapsPriority](Texture2D-streamingMipmapsPriority.md) property to increase the chance of a particular Texture mipmap level being selected by the mipmap streaming system.  
  
Additional resources: [ClearMinimumMipmapLevel](Texture2D.ClearMinimumMipmapLevel.md), [requestedMipmapLevel](Texture2D-requestedMipmapLevel.md).
