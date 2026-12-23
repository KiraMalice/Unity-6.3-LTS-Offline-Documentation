---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DynamicAtlasSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DynamicAtlasSettings.html"
source_sha256: 1d2578d5399f0d40ec12078886d9bd8ed5b823c75a300a00d580ea3d8892dad0
---

# DynamicAtlasSettings

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Contains the settings used by the dynamic atlas system.

### Static Properties

| Property | Description |
| --- | --- |
| [defaultFilters](UIElements.DynamicAtlasSettings-defaultFilters.md) | Default filters for a dynamic atlas. |
| [defaults](UIElements.DynamicAtlasSettings-defaults.md) | Specifies default values used to initialize the structure. |

### Properties

| Property | Description |
| --- | --- |
| [activeFilters](UIElements.DynamicAtlasSettings-activeFilters.md) | Defines the filters that the dynamic atlas system uses to exclude textures from the texture atlas. |
| [customFilter](UIElements.DynamicAtlasSettings-customFilter.md) | When a delegate is assigned, the dynamic atlas system calls it to determine whether or not a texture can be added to the atlas. |
| [maxAtlasSize](UIElements.DynamicAtlasSettings-maxAtlasSize.md) | Specifies the maximum size (width/height) of the atlas texture, in pixels. This value must be a power of two, and must be greater than or equal to minAtlasSize. |
| [maxSubTextureSize](UIElements.DynamicAtlasSettings-maxSubTextureSize.md) | Specifies the maximum size (width/height) of a texture that can be added to the atlas. When activeFilters contains DynamicAtlasFilters.Size, textures larger than this size are excluded from the atlas. Otherwise, this value is not used. |
| [minAtlasSize](UIElements.DynamicAtlasSettings-minAtlasSize.md) | Specifies the minimum size (width/height) of the atlas texture, in pixels. This value must be a power of two, and must be greater than 0 and less than or equal to maxAtlasSize. |
