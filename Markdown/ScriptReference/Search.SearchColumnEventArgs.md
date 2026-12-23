---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.SearchColumnEventArgs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.SearchColumnEventArgs.html"
source_sha256: b07874dcc039d118815412c374b34ff774aff94d5e49bb72f3335400ac2e87a0
---

# SearchColumnEventArgs

struct in
UnityEditor.Search

## Declaration

```csharp

```

### Description

Search column event arguments are used by [SearchColumn.getter](Search.SearchColumn-getter.md), [SearchColumn.drawer](Search.SearchColumn-drawer.md) and [SearchColumn.setter](Search.SearchColumn-setter.md) delegates.

### Properties

| Property | Description |
| --- | --- |
| [column](Search.SearchColumnEventArgs-column.md) | Search column being handled by the current event. |
| [context](Search.SearchColumnEventArgs-context.md) | Search context being used for the current event. |
| [focused](Search.SearchColumnEventArgs-focused.md) | Indicates if the search column cell is currently focused. |
| [item](Search.SearchColumnEventArgs-item.md) | Search item currently being used for the event. |
| [multiple](Search.SearchColumnEventArgs-multiple.md) | Indicates if multiple search results are currently selected when processing the current event. |
| [rect](Search.SearchColumnEventArgs-rect.md) | UnityEngine.Rect used to indicate the drawing boudaries of the SearchColumn.drawer event. |
| [selected](Search.SearchColumnEventArgs-selected.md) | Indicates if the search result is currently selected. |
| [value](Search.SearchColumnEventArgs-value.md) | Value obtained from SearchColumn.getter before calling SearchColumn.drawer. |
