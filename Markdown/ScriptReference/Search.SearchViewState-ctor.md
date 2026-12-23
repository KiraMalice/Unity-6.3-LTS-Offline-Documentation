---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchViewState-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchViewState-ctor.html"
source_sha256: c8b788a895f6a01d7d53ac3be270823526e2c85fae3b1d96526f9e0287826fd7
---

# SearchViewState Constructor

## Declaration

```csharp
public SearchViewState(Search.SearchContext context);
```

## Declaration

```csharp
public SearchViewState(Search.SearchContext context,
Search.SearchViewFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Initial search context. |
| flags | Initial search view flags. |

### Description

Create search view flags used to create a new Search window.

See [SearchService.ShowWindow](Search.SearchService.ShowWindow.md).

---

## Declaration

```csharp
public SearchViewState(Search.SearchContext context,
Search.SearchTable tableConfig,
Search.SearchViewFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Initial search context. |
| tableConfig | Initial search table configuration. |
| flags | Initial search view flags. |

### Description

Creates a search view that will be opened in table view.

---

## Declaration

```csharp
public SearchViewState(Search.SearchContext context,
Action<Object,bool> selectObjectHandler,
Action<Object> trackingObjectHandler,
string typeName,
Type filterType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Initial search context. |
| selectObjectHandler | Handler executed when the user has selected an object. |
| trackingObjectHandler | Handler executed when the user clicks on an item in the search view. |
| typeName | String type name used to filter items in the search results. This parameter can be defined if the concrete Type cannot be accessed. |
| filterType | Concrete type used to filter items in the search results. |

### Description

Creates a search view state that will be used to open a search picker using [SearchService.ShowPicker](Search.SearchService.ShowPicker.md).

---

## Declaration

```csharp
public SearchViewState(Search.SearchContext context,
Action<SearchItem,bool> selectHandler);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Initial search context. |
| selectHandler | Handler executed when the user has selected an search result. |

### Description

Creates a search view state that will be used to open a search picker using [SearchService.ShowPicker](Search.SearchService.ShowPicker.md).
