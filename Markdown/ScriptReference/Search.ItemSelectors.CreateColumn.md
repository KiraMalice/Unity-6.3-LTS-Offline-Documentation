---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ItemSelectors.CreateColumn.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ItemSelectors.CreateColumn.html"
source_sha256: 1daa548cb74be678d3379e7e3f2c819efa29902fdf60e09b10232abe808cb79c
---

# [ItemSelectors](Search.ItemSelectors.md).CreateColumn

## Declaration

```csharp
public static Search.SearchColumn CreateColumn(string path,
string selector,
string provider,
Search.SearchColumnFlags options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| path | Column path. |
| selector | Column selector. |
| provider | Column provider. |
| options | Column flags. |

### Returns

**SearchColumn**
Returna a search column.

### Description

Create a search column.

See [SearchProvider.fetchColumns](Search.SearchProvider-fetchColumns.md).
