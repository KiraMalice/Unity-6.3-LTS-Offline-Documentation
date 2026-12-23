---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchQueryError-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchQueryError-ctor.html"
source_sha256: 8084eb381234b445a0e2cbc1520f9e10d56ca4bfd58bbd0878375e3edf8fc7ab
---

# SearchQueryError Constructor

## Declaration

```csharp
public SearchQueryError(int index,
int length,
string reason,
Search.SearchContext context,
Search.SearchProvider provider,
bool fromSearchQuery,
Search.SearchQueryErrorType type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Index where the error occurred. |
| length | Length of the block that was being parsed. |
| reason | The reason for the error. |
| context | The context in which this error was logged. |
| provider | Which search provider logged this error. |
| fromSearchQuery | Set to true if this error comes from parsing the searchQuery. This will correctly offset the index with respect to the raw text. |
| type | The type of query error. See [SearchQueryErrorType](Search.SearchQueryErrorType.md). Defaults to [SearchQueryErrorType.Error](Search.SearchQueryErrorType.Error.md). |

### Description

Creates a new SearchQueryError.

---

## Declaration

```csharp
public SearchQueryError(Search.QueryError error,
Search.SearchContext context,
Search.SearchProvider provider,
bool fromSearchQuery);
```

### Parameters

| Parameter | Description |
| --- | --- |
| error | The original [QueryError](Search.QueryError.md). |
| context | The context in which this error was logged. |
| provider | Which search provider logged this error. |
| fromSearchQuery | Set to true if this error comes from parsing the searchQuery. This will correctly offset the index with respect to the raw text. |

### Description

Creates a new SearchQueryError from an existing [QueryError](Search.QueryError.md).
