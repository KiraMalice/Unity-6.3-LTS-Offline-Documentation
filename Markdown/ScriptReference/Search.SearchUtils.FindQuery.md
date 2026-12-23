---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchUtils.FindQuery.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchUtils.FindQuery.html"
source_sha256: 4fecb7c7bc720c33826776fe9ade429a4e8faeab71589ac11c9d6fcc896f7aec
---

# [SearchUtils](Search.SearchUtils.md).FindQuery

## Declaration

```csharp
public static Search.ISearchQuery FindQuery(string guid);
```

### Parameters

| Parameter | Description |
| --- | --- |
| guid | GUID of the search query. |

### Returns

**ISearchQuery**
Search query. Null if the system found no match.

### Description

Find a given search query given its GUID.
