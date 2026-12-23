---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchService.ShowContextual.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchService.ShowContextual.html"
source_sha256: b42557dcfe797e764c90233dcc83831963c03e85a32d74968443d9c80c62302d
---

# [SearchService](Search.SearchService.md).ShowContextual

## Declaration

```csharp
public static Search.ISearchView ShowContextual(params string[] providerIds);
```

### Parameters

| Parameter | Description |
| --- | --- |
| providerIds | Unique IDs of search providers to enable when opening the search view. |

### Returns

**ISearchView**
Returns the search view window instance.

### Description

Open the search window using a specific context (activating specific filters).

```csharp
[MenuItem("Tools/Search Menus _F1")]
public static void SearchMenuItems()
{
    SearchService.ShowContextual("menu");
}
```
