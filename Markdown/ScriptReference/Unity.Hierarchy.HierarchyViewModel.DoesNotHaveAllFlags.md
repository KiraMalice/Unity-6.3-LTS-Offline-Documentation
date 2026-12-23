---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.DoesNotHaveAllFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.DoesNotHaveAllFlags.html"
source_sha256: f6a3cbd1dee27543446a3d4a652aa4c0a66d43701ed92bedf5d5ca4a9ffa4e44
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).DoesNotHaveAllFlags

## Declaration

```csharp
public bool DoesNotHaveAllFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**bool**
`true` if none of the node have all of the flags set, `false` otherwise.

### Description

Gets whether or not all of the specified flags are not set on any hierarchy node.

---

## Declaration

```csharp
public bool DoesNotHaveAllFlags(ref Unity.Hierarchy.HierarchyNode node,
Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| flags | The hierarchy node flags. |

### Returns

**bool**
`true` if all of the flags are not set, `false` otherwise.

### Description

Gets whether or not all of the specified flags are not set on the hierarchy node.
