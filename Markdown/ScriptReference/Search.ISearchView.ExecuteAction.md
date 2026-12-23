---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ISearchView.ExecuteAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ISearchView.ExecuteAction.html"
source_sha256: da33cb8ba471f207e21c0b2418bf483b53417c56406eff2cbaa977b79c1a8745
---

# [ISearchView](Search.ISearchView.md).ExecuteAction

## Declaration

```csharp
public void ExecuteAction(Search.SearchAction action,
SearchItem[] items,
bool endSearch);
```

### Parameters

| Parameter | Description |
| --- | --- |
| action | The search action to execute. |
| items | The items to search. |
| endSearch | If true, executing this action closes the Search window if the action and the window's state permit it. |

### Description

Executes a Search action on a given list of items.
