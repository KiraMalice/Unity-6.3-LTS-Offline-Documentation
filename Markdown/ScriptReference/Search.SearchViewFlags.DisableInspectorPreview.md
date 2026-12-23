---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchViewFlags.DisableInspectorPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchViewFlags.DisableInspectorPreview.html"
source_sha256: fe209c00f7d1fd1ad8fbc45efc265eecaf0774baaaece4ecb3f5e836463f75fe
---

# [SearchViewFlags](Search.SearchViewFlags.md).DisableInspectorPreview

## Declaration

```csharp

```

### Description

This flag disables the use of the Inspector Preview in the Search Picker window.

This flag is not set by default. When it is set, the Search Picker window will not show any panel or button related to the Inspector Preview. The flag [OpenInspectorPreview](Search.SearchViewFlags.OpenInspectorPreview.md) will not work when [DisableInspectorPreview](Search.SearchViewFlags.DisableInspectorPreview.md) is set.

```csharp
[SearchContext("t:material", "asset", SearchViewFlags.DisableInspectorPreview)]
public Material selectMaterial;
```
