---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.CreateSceneResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.CreateSceneResult.html"
source_sha256: a392de1a4a5b06ece72d851928c7440833187683ba4f06f0dd095530d6b49eef
---

# [SearchUtils](Search.SearchUtils.md).CreateSceneResult

## Declaration

```csharp
public static Search.SearchItem CreateSceneResult(Search.SearchContext context,
Search.SearchProvider sceneProvider,
GameObject go);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Search context used to yield this item. |
| sceneProvider | Source search provider. Can be the scene provider obtained with [SearchService.GetProvider](Search.SearchService.GetProvider.md) using the id "scene". |
| go | Scene game object instance to create the new search item. |

### Returns

**SearchItem**
Scene search item that can be yielded by your custom provider.

### Description

Creates a search item compatible with the scene provider.
