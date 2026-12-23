---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.RefreshFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.RefreshFlags.html"
source_sha256: fb8e39498c5a85c01ceb225bfa37130fb04a3c54b0358b8d49afc3638e21ce59
---

# RefreshFlags

enumeration

## Declaration

```csharp

```

### Description

Refresh flags are used to indicate why search view needs to be refreshed or updated.

### Properties

| Property | Description |
| --- | --- |
| [None](Search.RefreshFlags.None.md) | No particular refresh reason were specified. |
| [Default](Search.RefreshFlags.Default.md) | Normal refresh. |
| [StructureChanged](Search.RefreshFlags.StructureChanged.md) | The structure of the current selection data has changed (i.e. the selected scene object got a new component). |
| [DisplayModeChanged](Search.RefreshFlags.DisplayModeChanged.md) | The display mode or item size has changed. |
| [ItemsChanged](Search.RefreshFlags.ItemsChanged.md) | The search item list has been updated. |
| [GroupChanged](Search.RefreshFlags.GroupChanged.md) | The current item group has changed. In example, the user selected a new search tab. |
| [QueryStarted](Search.RefreshFlags.QueryStarted.md) | A search query is about to be executed. |
| [QueryCompleted](Search.RefreshFlags.QueryCompleted.md) | A search query has completed. |
