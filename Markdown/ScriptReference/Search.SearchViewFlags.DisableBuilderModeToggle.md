---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchViewFlags.DisableBuilderModeToggle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchViewFlags.DisableBuilderModeToggle.html"
source_sha256: ec533467c5a4f13ed133c0fff8b0163592faadcd111704a1e56d089405b18b49
---

# [SearchViewFlags](Search.SearchViewFlags.md).DisableBuilderModeToggle

## Declaration

```csharp

```

### Description

This flag disables the ability to switch between text mode and builder mode.

This flag is not set by default. When it is set, the Search Picker window will not be able to switch between text mode and builder mode, no matter what mode it is already in.

```csharp
[SearchContext("t:material", "asset", SearchViewFlags.DisableBuilderModeToggle)]
public Material selectMaterial;
```
