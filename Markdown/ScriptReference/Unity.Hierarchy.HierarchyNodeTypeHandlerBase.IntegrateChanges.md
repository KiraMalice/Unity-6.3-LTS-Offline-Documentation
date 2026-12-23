---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyNodeTypeHandlerBase.IntegrateChanges.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyNodeTypeHandlerBase.IntegrateChanges.html"
source_sha256: 482ee02d0481f5b97191e35b937a11cfd0891887879d73381ec06f57ac4d5ddd
---

**Method group is Obsolete**

# [HierarchyNodeTypeHandlerBase](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.md).IntegrateChanges

## Declaration

```csharp
Obsolete 


protected bool IntegrateChanges(Unity.Hierarchy.HierarchyCommandList cmdList);
```

### Parameters

| Parameter | Description |
| --- | --- |
| cmdList | A hierarchy command list that can modify the hierarchy. |

### Returns

**bool**
`true` if more invocations are needed to complete integrating changes, and `false` if the handler is done integrating changes.

### Description

Callback that determines if changes from an update need to be integrated into the hierarchy. `IntegrateChanges` is called after ChangesPending returns `true`. When the hierarchy is updated, `ChangesPending` is called on all registered node ype handlers. If they return true, then `IntegrateChanges` is called on them. If they return false, then `IntegrateChanges` is not called on them.
