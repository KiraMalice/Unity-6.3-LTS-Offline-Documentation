---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyNodeTypeHandlerBase.ChangesPending.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyNodeTypeHandlerBase.ChangesPending.html"
source_sha256: 738ce7e23b02b87ff1ddba52991c2ad1cdf9241f5b23ad71b89adee6ad2f58f9
---

**Method group is Obsolete**

# [HierarchyNodeTypeHandlerBase](Unity.Hierarchy.HierarchyNodeTypeHandlerBase.md).ChangesPending

## Declaration

```csharp
Obsolete 


protected bool ChangesPending();
```

### Returns

**bool**
`true` if changes are pending, `false` otherwise.

### Description

Callback that determines if pending changes from a registered node type handler need to be applied to the hierarchy. When the hierarchy is updated, `ChangesPending` is called on all registered node ype handlers. If they return true, then `IntegrateChanges` is called on them. If they return false, then `IntegrateChanges` is not called on them.
