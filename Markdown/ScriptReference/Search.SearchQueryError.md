---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchQueryError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchQueryError.html"
source_sha256: c34245f2bf18baff0a4f8db9b6101b869cd5b0bc1317ecf09c8e5589cb2a196d
---

# SearchQueryError

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Represents a query parsing error.

This class is only used in the context of [SearchProviders](Search.SearchProvider.md), when performing a search. It allows a [SearchProvider](Search.SearchProvider.md) to report error during the parsing of the search query. Here is an example of a [SearchProvider](Search.SearchProvider.md) that uses a [QueryEngine](Search.QueryEngine_1.md) and reports parsing errors:

```csharp
var query = m_QueryEngine.ParseQuery(context.searchQuery);
if (!query.valid)
{
    context.AddSearchQueryErrors(query.errors.Select(e => new SearchQueryError(e, context, this)));
    return Array.Empty<SearchItem>();
}
```

In the previous example, the function "Search" would be called by the provider's [fetchItem](Search.SearchProvider.fetchItem.md).  
  
In the Search window, the errors are shown when there is no result available.
![](../../StaticFiles/ScriptRefImages/Example_SearchQueryError.png).

### Properties

| Property | Description |
| --- | --- |
| [context](Search.SearchQueryError-context.md) | The context in which this error was logged. |
| [index](Search.SearchQueryError-index.md) | Index where the error occurred. |
| [length](Search.SearchQueryError-length.md) | Length of the block that was being parsed. |
| [provider](Search.SearchQueryError-provider.md) | Which search provider logged this error. |
| [reason](Search.SearchQueryError-reason.md) | The reason for the error. |
| [type](Search.SearchQueryError-type.md) | The type of query error. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SearchQueryError](Search.SearchQueryError-ctor.md) | Creates a new SearchQueryError. |
