---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ISearchQuery.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ISearchQuery.html"
source_sha256: aee6bb260be1011b2ff71c301531d18d764d15634806e0ef033f3a5b2aaa140f
---

# ISearchQuery

interface in
UnityEditor.Search

## Declaration

```csharp

```

### Description

This search query interface is used when handling search query objects. These can be either assets saved in the user project or saved in the user preferences.

### Properties

| Property | Description |
| --- | --- |
| [creationTime](Search.ISearchQuery-creationTime.md) | Indicates the binary long time of when the search query was created. |
| [details](Search.ISearchQuery-details.md) | Search query description. |
| [displayName](Search.ISearchQuery-displayName.md) | Search query display name used in the UI. |
| [filePath](Search.ISearchQuery-filePath.md) | Indicates where the search query is saved on disk. |
| [guid](Search.ISearchQuery-guid.md) | Unique GUID of the search query. |
| [isSearchTemplate](Search.ISearchQuery-isSearchTemplate.md) | Indicates if the search query is displayed as a search template in the search view home page. |
| [itemCount](Search.ISearchQuery-itemCount.md) | Provides a preview of how many results this query might yield if executed. |
| [lastUsedTime](Search.ISearchQuery-lastUsedTime.md) | Indicates the last time the query was executed. |
| [searchText](Search.ISearchQuery-searchText.md) | Search query text. |
| [thumbnail](Search.ISearchQuery-thumbnail.md) | Search query icon thumbnail set by the user if any. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetName](Search.ISearchQuery.GetName.md) | Returns the formatted name of the query depending on its source. |
| [GetProviderIds](Search.ISearchQuery.GetProviderIds.md) | Returns the list of provider ids that search query is executed with. |
| [GetProviderTypes](Search.ISearchQuery.GetProviderTypes.md) | Returns the list of aggregated type ids the search query executes with. |
| [GetSearchTable](Search.ISearchQuery.GetSearchTable.md) | Returns the query search table configuration if any. |
| [GetViewState](Search.ISearchQuery.GetViewState.md) | Returns the search query view state. |
