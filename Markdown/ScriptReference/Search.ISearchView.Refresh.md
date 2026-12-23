---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ISearchView.Refresh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ISearchView.Refresh.html"
source_sha256: d72fc3b567e3a1c5b9f466226de1c2bb67b1829ad4604830978a7cffa48e70bd
---

# [ISearchView](Search.ISearchView.md).Refresh

## Declaration

```csharp
public void Refresh(Search.RefreshFlags reason);
```

### Parameters

| Parameter | Description |
| --- | --- |
| reason | The refresh flags give some additional context and reasons why the view needs to be updated. |

### Description

Triggers a refresh of the search view and refetches all the search items from enabled search providers.
