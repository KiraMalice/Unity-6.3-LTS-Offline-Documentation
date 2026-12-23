---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.HasAllFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.HasAllFlags.html"
source_sha256: 270d7fc006a83808ad00f7cd2513e5938ab9d53a4ff497ed28df32d1d1e1bf34
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).HasAllFlags

## Declaration

```csharp
public bool HasAllFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**bool**
`true` if any node have all of the flags set, `false` otherwise.

### Description

Gets whether or not all of the specified flags are set on any hierarchy node.

---

## Declaration

```csharp
public bool HasAllFlags(ref Unity.Hierarchy.HierarchyNode node,
Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| flags | The hierarchy node flags. |

### Returns

**bool**
`true` if all of the flags are set, `false` otherwise.

### Description

Gets whether or not all of the specified flags are set on the hierarchy node.
