---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchMonitor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchMonitor.html"
source_sha256: 777564a4facf82c42641313171ff745df99f5991358af49d24488c3528b0d3f1
---

# SearchMonitor

class in
UnityEditor.Search

## Declaration

```csharp

```

### Description

The search monitor is responsible to track any changes that occurs in Unity in order to update search indexes or other search data structure at runtime.

### Static Properties

| Property | Description |
| --- | --- |
| [pending](Search.SearchMonitor-pending.md) | Indicates if the changes still need to be processed by the search backend. |

### Static Methods

| Method | Description |
| --- | --- |
| [GetDiff](Search.SearchMonitor.GetDiff.md) | Returns the assets that changed since a point in time. |
| [GetView](Search.SearchMonitor.GetView.md) | Returns a SearchMonitorView to access Search's main PropertyDatabases. |
| [RaiseContentRefreshed](Search.SearchMonitor.RaiseContentRefreshed.md) | Mark content to be refreshed. |
| [Reset](Search.SearchMonitor.Reset.md) | Reset the search property database content, invalidating all caches. |

### Events

| Event | Description |
| --- | --- |
| [contentRefreshed](Search.SearchMonitor-contentRefreshed.md) | Event invoked when some content has changed. |
| [documentsInvalidated](Search.SearchMonitor-documentsInvalidated.md) | Event raised when documents get invalidated. |
| [objectChanged](Search.SearchMonitor-objectChanged.md) | Event raised when an UnityEngine.Object changed. |
| [sceneChanged](Search.SearchMonitor-sceneChanged.md) | Event raised when the current loaded scene changes that might affect search results. |
