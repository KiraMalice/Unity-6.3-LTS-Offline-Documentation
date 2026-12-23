---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.ISearchWindowProvider.OnSelectEntry.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.ISearchWindowProvider.OnSelectEntry.html"
source_sha256: 96181db2ad6440ec3bf1945be2f1350e27c9413462da079662dbd50e57028322
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [ISearchWindowProvider](Experimental.GraphView.ISearchWindowProvider.md).OnSelectEntry

## Declaration

```csharp
public bool OnSelectEntry(Experimental.GraphView.SearchTreeEntry SearchTreeEntry,
Experimental.GraphView.SearchWindowContext context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| SearchTreeEntry | The selected entry. |
| context | Contextual data to pass to the search window when it is first created. |

### Description

Selects an entry in the search tree list.
