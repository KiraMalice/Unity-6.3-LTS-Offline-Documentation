---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchMonitorView.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchMonitorView.html"
source_sha256: 4055d2101e3dc507480ab1e36017c4025e10acf5e870fc6ce622352c3b7dd29b
---

# SearchMonitorView

struct in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Scoped search monitor view.

This struct provides a view on Search's main [PropertyDatabases](Search.PropertyDatabase.md). Search offers some convenient [PropertyDatabases](Search.PropertyDatabase.md) to cache data. If this data comes from scenes or assets, those will be invalidated automatically whenever the scene or asset changes. If it comes from another source, you need to manage the invalidation process yourself with [Invalidate](Search.SearchMonitorView.Invalidate.md) and [InvalidateDocument](Search.SearchMonitorView.InvalidateDocument.md).

### Public Methods

| Method | Description |
| --- | --- |
| [Invalidate](Search.SearchMonitorView.Invalidate.md) | Mark a document property to be invalided. |
| [InvalidateDocument](Search.SearchMonitorView.InvalidateDocument.md) | Mark a document to be invalidated. |
| [StoreAlias](Search.SearchMonitorView.StoreAlias.md) | Store a property alias in the property string table. |
| [StoreProperty](Search.SearchMonitorView.StoreProperty.md) | Store a property value. |
| [TryLoadAlias](Search.SearchMonitorView.TryLoadAlias.md) | Gets a property alias if any. |
| [TryLoadProperty](Search.SearchMonitorView.TryLoadProperty.md) | Loads a property if any. |
