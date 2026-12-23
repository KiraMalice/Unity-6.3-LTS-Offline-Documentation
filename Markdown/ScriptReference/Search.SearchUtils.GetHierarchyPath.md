---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.GetHierarchyPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.GetHierarchyPath.html"
source_sha256: d8347ad0dc1db946581aecdfb6ba8662d3ed8e2e226cfcdf602504cf11274dfb
---

# [SearchUtils](Search.SearchUtils.md).GetHierarchyPath

## Declaration

```csharp
public static string GetHierarchyPath(GameObject gameObject,
bool includeScene);
```

### Parameters

| Parameter | Description |
| --- | --- |
| gameObject | GameObject to extract a path from. |
| includeScene | If true, will append the scene name to the path. |

### Returns

**string**
Returns the path of a GameObject.

### Description

Get the hierarchy path of a GameObject including the scene name if includeScene is set to true.

```csharp
static string FetchDescription(SearchItem item, SearchContext context)
{
    var go = ObjectFromItem(item);
    return (item.description = SearchUtils.GetHierarchyPath(go));
}
```
