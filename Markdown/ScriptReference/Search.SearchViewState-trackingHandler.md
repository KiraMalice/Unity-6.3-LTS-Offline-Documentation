---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchViewState-trackingHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchViewState-trackingHandler.html"
source_sha256: 0cd8d30b820d69b45efce07cda65316c03b0ace6a6d109435b370767f901f66c
---

# [SearchViewState](Search.SearchViewState.md).trackingHandler

## Declaration

```csharp
public Action<SearchItem> trackingHandler;
```

### Description

External handler triggered each time the user clicks on an item in the search view.

In example, this handler can be used to ping a corresponding object in the project browser.
