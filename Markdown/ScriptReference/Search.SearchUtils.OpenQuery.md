---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.OpenQuery.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.OpenQuery.html"
source_sha256: 820577c7efbce63d8844dbce5f3c941a59be207b6b2c89ccadd406edcdb011bc
---

# [SearchUtils](Search.SearchUtils.md).OpenQuery

## Declaration

```csharp
public static Search.ISearchView OpenQuery(Search.ISearchQuery sq,
Search.SearchFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sq | Search query. |
| flags | Additional flags to execute the query. |

### Returns

**ISearchView**
Search view if the query was successfully executed.

### Description

Open a search view for a given query.
