---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.HierarchyViewModel.DoesNotHaveAnyFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.HierarchyViewModel.DoesNotHaveAnyFlags.html"
source_sha256: f7f0088fad0493163c7d72a9e3166786d5ebc343ca304d0896b99df1f0236f4b
---

# [HierarchyViewModel](Unity.Hierarchy.HierarchyViewModel.md).DoesNotHaveAnyFlags

## Declaration

```csharp
public bool DoesNotHaveAnyFlags(Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| flags | The hierarchy node flags. |

### Returns

**bool**
`true` if none of the node have any of the flags set, `false` otherwise.

### Description

Gets whether or not any of the specified flags are not set on any hierarchy node.

---

## Declaration

```csharp
public bool DoesNotHaveAnyFlags(ref Unity.Hierarchy.HierarchyNode node,
Unity.Hierarchy.HierarchyNodeFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| node | The hierarchy node. |
| flags | The hierarchy node flags. |

### Returns

**bool**
`true` if none of the flags are set, `false` otherwise.

### Description

Gets whether or not any of the specified flags are not set on the hierarchy node.
