---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchProvider-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchProvider-ctor.html"
source_sha256: c9d215dc1bc798b5618ea670db6fdee129fbb6e34e069fe88d17d6039eb8488c
---

# SearchProvider Constructor

## Declaration

```csharp
public SearchProvider(string id);
```

## Declaration

```csharp
public SearchProvider(string id,
string displayName);
```

## Declaration

```csharp
public SearchProvider(string id,
Func<SearchContext,List<SearchItem>,SearchProvider,object> fetchItemsHandler);
```

## Declaration

```csharp
public SearchProvider(string id,
Func<SearchContext,SearchProvider,object> fetchItemsHandler);
```

## Declaration

```csharp
public SearchProvider(string id,
string displayName,
Func<SearchContext,SearchProvider,object> fetchItemsHandler);
```

## Declaration

```csharp
public SearchProvider(string id,
string displayName,
Func<SearchContext,List<SearchItem>,SearchProvider,object> fetchItemsHandler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | Search Provider unique ID. |
| displayName | Search Provider pretty name, used to display in UI. |
| fetchItemsHandler | Handler responsible for populating a list of SearchItems according to a query. |

### Description

Create a new SearchProvider.

For different use cases see [SearchProvider](Search.SearchProvider.md), [SearchProvider.id](Search.SearchProvider-id.md), [SearchProvider.isExplicitProvider](Search.SearchProvider-isExplicitProvider.md), [SearchProvider.priority](Search.SearchProvider-priority.md).
