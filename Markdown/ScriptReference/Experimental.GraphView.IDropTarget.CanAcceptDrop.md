---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.IDropTarget.CanAcceptDrop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.IDropTarget.CanAcceptDrop.html"
source_sha256: fe5e051ab4d6f0367343b721c7cfa5bee37681b8881b67317c13711c5bd269d3
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [IDropTarget](Experimental.GraphView.IDropTarget.md).CanAcceptDrop

## Declaration

```csharp
public bool CanAcceptDrop(List<ISelectable> selection);
```

### Parameters

| Parameter | Description |
| --- | --- |
| selection | Selected elements. |

### Returns

**bool**
Returns true if the dragged source can be dropped on the target interface. Returns false otherwise.

### Description

Indicates if the dragged source can be dropped on the target interface.
