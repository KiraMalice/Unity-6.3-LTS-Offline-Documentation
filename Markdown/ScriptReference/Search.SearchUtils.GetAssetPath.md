---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.GetAssetPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.GetAssetPath.html"
source_sha256: 7d089c4667e6bbe2a39152d9eeb86a0308ca89876d1f071f5ed8633665c3feac
---

# [SearchUtils](Search.SearchUtils.md).GetAssetPath

## Declaration

```csharp
public static string GetAssetPath(ref Search.SearchItem item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| item | Search item. |

### Returns

**string**
Asset path of the item or null if none can be found.

### Description

Returns the asset path of a search item if any.

The returned asset path depends on the [SearchProvider](Search.SearchProvider.md) of the item.
