---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchContext-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchContext-ctor.html"
source_sha256: 91a5a62a551208eee1056d05213d54ff7cef095a79fc67e05ac57882a5e0aa63
---

# SearchContext Constructor

## Declaration

```csharp
public SearchContext(IEnumerable<SearchProvider> providers,
string searchText,
Search.SearchFlags options);
```

## Declaration

```csharp
public SearchContext(IEnumerable<SearchProvider> providers,
string searchText);
```

## Declaration

```csharp
public SearchContext(IEnumerable<SearchProvider> providers);
```

### Parameters

| Parameter | Description |
| --- | --- |
| providers | The list of search providers used to resolve the specified query. |
| searchText | The search query to perform. |
| options | A set of options that help evaluate the query. |

### Description

Creates a new search context.
