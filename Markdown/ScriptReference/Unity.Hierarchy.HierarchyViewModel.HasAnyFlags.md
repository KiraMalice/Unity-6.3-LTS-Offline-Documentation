---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.HasAnyFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.HasAnyFlags.html"
source_sha256: 4727bcf677f6294bac98e2833928bef3a7128df0d178cfce0ee8c58640b1299e
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).HasAnyFlags

## Declaration

```csharp
public bool HasAnyFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**bool**
`true` if any node have any of the flags set, `false` otherwise.

### Description

Gets whether or not any of the specified flags are set on any hierarchy node.

---

## Declaration

```csharp
public bool HasAnyFlags(ref Unity.Hierarchy.HierarchyNode node,
Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| flags | The hierarchy node flags. |

### Returns

**bool**
`true` if any of the flags are set, `false` otherwise.

### Description

Gets whether or not any of the specified flags are set on the hierarchy node.
