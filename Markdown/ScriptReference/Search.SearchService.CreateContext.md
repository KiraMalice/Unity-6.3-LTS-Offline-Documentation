---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchService.CreateContext.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchService.CreateContext.html"
source_sha256: cdacacdcc6711d8ec1557d73d336ff22055295ec74ec9e777f3e700a1c46329c
---

# [SearchService](Search.SearchService.md).CreateContext

## Declaration

```csharp
public static Search.SearchContext CreateContext(string searchText);
```

## Declaration

```csharp
public static Search.SearchContext CreateContext(string searchText,
Search.SearchFlags flags);
```

## Declaration

```csharp
public static Search.SearchContext CreateContext(Search.SearchProvider provider,
string searchText);
```

## Declaration

```csharp
public static Search.SearchContext CreateContext(string providerId,
string searchText,
Search.SearchFlags flags);
```

## Declaration

```csharp
public static Search.SearchContext CreateContext(IEnumerable<string> providerIds,
string searchText,
Search.SearchFlags flags);
```

## Declaration

```csharp
public static Search.SearchContext CreateContext(IEnumerable<SearchProvider> providers,
string searchText,
Search.SearchFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| searchText | Search Query. |
| provider | Search provider (This search provider does not need to be active or registered). |
| providerId | Unique search provider ID string (i.e. asset, scene, find, etc.) |
| providerIds | List of search provider IDs. |
| providers | List of search providers. |
| flags | Options defining how the query is performed. |

### Returns

**SearchContext**
Returns a new SearchContext.

### Description

Creates context from a list of search provider IDs.

```csharp
using UnityEditor;
using UnityEditor.Search;
using UnityEngine;

static class Example_SearchService_CreateContext
{
    [MenuItem("Examples/SearchService/CreateContext")]
    public static void Run()
    {
        using var searchContext = SearchService.CreateContext("scene", "camera");
        using var results = SearchService.Request(searchContext, SearchFlags.Synchronous);
        {
            foreach (var label in results.Select(r => r.GetLabel(searchContext)))
                Debug.Log(label);
        }
    }
}
```
