---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.CreateGroupProvider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.CreateGroupProvider.html"
source_sha256: 5d612e2a9bde9d7fed38b8a787d4c401dd777b6ed4a2c8c8ab88903966d1e3c3
---

# [SearchUtils](Search.SearchUtils.md).CreateGroupProvider

## Declaration

```csharp
public static Search.SearchProvider CreateGroupProvider(Search.SearchProvider templateProvider,
string groupId,
int groupPriority,
bool cacheProvider);
```

### Parameters

| Parameter | Description |
| --- | --- |
| templateProvider | Search provider template to copy. |
| groupId | New group id. This id is also used as the display name for the group tab if displayed in the [ISearchView](Search.ISearchView.md). |
| groupPriority | Priority used to order the group tab in the [ISearchView](Search.ISearchView.md). |
| cacheProvider | Ask the system to cache the provider in case the function gets called with the same ID later. |

### Returns

**SearchProvider**
A new search provider that can be used temporarily for a given search session.

### Description

Copy of a search provider to create a new group copy.

This can be useful to base a new search provider on an existing one simply by replacing a few handlers. Note that this search provider will not be globally available, in example with [SearchService.GetProvider](Search.SearchService.GetProvider.md).

```csharp
static SearchProvider CreateDecalProvider()
{
    var assetProvider = SearchService.GetProvider("asset");
    var decalProvider = SearchUtils.CreateGroupProvider(assetProvider, "Decals", 0, true);
    decalProvider.fetchPropositions = EnumerateDecalPropositions;
    return decalProvider;
}
```
