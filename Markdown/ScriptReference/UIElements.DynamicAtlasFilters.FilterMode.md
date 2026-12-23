---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DynamicAtlasFilters.FilterMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DynamicAtlasFilters.FilterMode.html"
source_sha256: 34326e356fa5d623547f1269f0b8a9f6b1e0d479a3e501a146f153c4ba489526
---

# [DynamicAtlasFilters](UIElements.DynamicAtlasFilters.md).FilterMode

## Declaration

```csharp

```

### Description

Excludes textures that use a filter mode that the atlas does not support.  
  
 This filter is disabled by default. You can enable it to prevent artifacts that might occur when
the atlas does not support the texture's filter mode, and cannot sample the texture correctly. However,
because excluding textures from the atlas can reduce performance, the default behavior is preferable in most cases.  
  
 On GLES3 (and later) devices, the atlas supports more than one filter mode, so you should not need
to enable this filter.
