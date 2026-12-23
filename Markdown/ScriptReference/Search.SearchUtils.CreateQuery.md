---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.CreateQuery.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.CreateQuery.html"
source_sha256: 378dd2b9fcc71d85e102500042db7eca7cbceace0c60d3ff39d2290607a0ccaf
---

# [SearchUtils](Search.SearchUtils.md).CreateQuery

## Declaration

```csharp
public static Search.ISearchQuery CreateQuery(ref string name,
Search.SearchContext context,
Search.SearchTable tableConfig);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the query. |
| context | Search context used to execute the query. |
| tableConfig | Search table used to populate the table view. Can be null. |

### Returns

**ISearchQuery**
Returns a new search query object.

### Description

Creates a new search query.

This search query needs to be persisted manually.
