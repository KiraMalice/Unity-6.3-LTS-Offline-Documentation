---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.GraphView.StackNode.CanAcceptDrop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.GraphView.StackNode.CanAcceptDrop.html"
source_sha256: 4d5430670f0f354d91f8f68186e0fb08ff7bfab7f05475cd2357600c42fa2d75
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [StackNode](Experimental.GraphView.StackNode.md).CanAcceptDrop

## Declaration

```csharp
public bool CanAcceptDrop(List<ISelectable> selection);
```

### Parameters

| Parameter | Description |
| --- | --- |
| selection | "The selected GraphElements to be checked. |

### Returns

**bool**
Returns true if this StackNode accepts the current drop event. Returns false otherwise.

### Description

Indicates whether this StackNode accepts the current drop event.
