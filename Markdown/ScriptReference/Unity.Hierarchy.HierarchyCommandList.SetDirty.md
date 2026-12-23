---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyCommandList.SetDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyCommandList.SetDirty.html"
source_sha256: bfe6ef3041a36abb5369a1544bb937d3a3d0de72dacfdac9999746209e28048c
---

# [HierarchyCommandList](Unity.Hierarchy.HierarchyCommandList.md).SetDirty

## Declaration

```csharp
public bool SetDirty();
```

### Returns

**bool**
`true` if the command was appended to the list, `false` otherwise.

### Description

Force an update of the hierarchy, even if no changes are pending.
