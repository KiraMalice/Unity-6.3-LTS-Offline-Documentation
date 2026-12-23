---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.GetTransformPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.GetTransformPath.html"
source_sha256: 8a3e6e5da3c0cf98c1b36977fb3ccf6f7b9ee45d9b38eb0db955407f8439649b
---

# [SearchUtils](Search.SearchUtils.md).GetTransformPath

## Declaration

```csharp
public static string GetTransformPath(Transform tform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tform | Transform to extract name from. |

### Returns

**string**
Returns a transform name using "/" as hierarchy separator.

### Description

Format the pretty name of a Transform component by appending all the parent hierarchy names.

```csharp
static string FetchLabel(SearchItem item, SearchContext context)
{
    if (item.label != null)
        return item.label;

    var go = ObjectFromItem(item);
    if (!go)
        return item.id;

    var transformPath = SearchUtils.GetTransformPath(go.transform);
    var components = go.GetComponents<Component>();
    if (components.Length > 2 && components[1] && components[components.Length - 1])
        item.label = $"{transformPath} ({components[1].GetType().Name}..{components[components.Length - 1].GetType().Name})";
    else if (components.Length > 1 && components[1])
        item.label = $"{transformPath} ({components[1].GetType().Name})";
    else
        item.label = $"{transformPath} ({item.id})";

    return item.label;
}
```
