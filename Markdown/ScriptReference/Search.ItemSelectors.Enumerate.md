---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ItemSelectors.Enumerate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ItemSelectors.Enumerate.html"
source_sha256: 75735d22c802aca6d6d4d9b4f032f662212f0715eecd6f18c083e34d88511703
---

# [ItemSelectors](Search.ItemSelectors.md).Enumerate

## Declaration

```csharp
public static IEnumerable<SearchColumn> Enumerate(IEnumerable<SearchItem> items);
```

### Parameters

| Parameter | Description |
| --- | --- |
| items | Search items. |

### Returns

**IEnumerable<SearchColumn>**
Search columns.

### Description

Enumerate search column for a given set of search items.

See [SearchProvider.fetchColumns](Search.SearchProvider-fetchColumns.md).
