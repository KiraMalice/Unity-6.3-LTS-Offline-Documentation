---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DynamicAtlasSettings-maxSubTextureSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DynamicAtlasSettings-maxSubTextureSize.html"
source_sha256: 471dbe6d813a2a4a922a3bb99db73bd35c6d027e0a3cbb9f101b13bfd8ebc1c8
---

# [DynamicAtlasSettings](UIElements.DynamicAtlasSettings.md).maxSubTextureSize

## Declaration

```csharp
public int maxSubTextureSize;
```

### Description

Specifies the maximum size (width/height) of a texture that can be added to the atlas. When activeFilters
contains [DynamicAtlasFilters.Size](UIElements.DynamicAtlasFilters.Size.md), textures larger than this size are excluded from the atlas. Otherwise, this
value is not used.
