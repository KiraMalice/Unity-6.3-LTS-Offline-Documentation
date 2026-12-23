---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.ITableView.OpenContextualMenu.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.ITableView.OpenContextualMenu.html"
source_sha256: 0b5e1e952db6383893c6ca0c8a2f97f63ea575316b809dc86440ebc6ffadc27e
---

# [ITableView](Search.ITableView.md).OpenContextualMenu

## Declaration

```csharp
public bool OpenContextualMenu(Event evt,
Search.SearchItem item);
```

### Parameters

| Parameter | Description |
| --- | --- |
| evt | Current UI event. |
| item | Selected item. |

### Returns

**bool**
Returns true if the event was handled.

### Description

Invoked when the user opens a contextual menu on the selected search item row.
