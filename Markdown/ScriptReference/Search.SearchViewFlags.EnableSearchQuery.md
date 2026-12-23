---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchViewFlags.EnableSearchQuery.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchViewFlags.EnableSearchQuery.html"
source_sha256: 9bf967ad2224404c3da2d319dd6b9580ea26f8e6a95296bb1f531f48ac6f9918
---

# [SearchViewFlags](Search.SearchViewFlags.md).EnableSearchQuery

## Declaration

```csharp

```

### Description

This flag enables the use of the Saved Searches workflow in the Search Picker window.

This flag is not set by default. When it is not set, the Search Picker window will not show any panel or button related to the Saved Searches workflow. The flag [OpenLeftSidePanel](Search.SearchViewFlags.OpenLeftSidePanel.md) will not work without [EnableSearchQuery](Search.SearchViewFlags.EnableSearchQuery.md).

```csharp
[SearchContext("t:material", "asset", SearchViewFlags.EnableSearchQuery)]
public Material selectMaterial;
```
