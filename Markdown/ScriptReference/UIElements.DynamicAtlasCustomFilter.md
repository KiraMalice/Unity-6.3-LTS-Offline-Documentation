---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DynamicAtlasCustomFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DynamicAtlasCustomFilter.html"
source_sha256: 266bf27f186c5394241a7c1d35e78780eeb274e2a2873d275534afcb93ca2346
---

# DynamicAtlasCustomFilter

## Declaration

```csharp
public delegate bool DynamicAtlasCustomFilter(Texture2D texture,
ref UIElements.DynamicAtlasFilters filtersToApply);
```

### Parameters

| Parameter | Description |
| --- | --- |
| texture | The texture to filter. |
| filtersToApply | The filters the dynamic atlas applies when the delegate returns `true`. by default, this value is equal to [DynamicAtlasSettings.activeFilters](UIElements.DynamicAtlasSettings-activeFilters.md). |

### Returns

**bool**
When `false`, the texture cannot be added to the atlas. When `true` the texture is added to the atlas,
as long as it is not excluded by filtersToApply.

### Description

Delegate that can be used as a custom filter for the dynamic atlas.
