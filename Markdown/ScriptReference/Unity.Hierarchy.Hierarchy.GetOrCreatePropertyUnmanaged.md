---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Hierarchy.Hierarchy.GetOrCreatePropertyUnmanaged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Hierarchy.Hierarchy.GetOrCreatePropertyUnmanaged.html"
source_sha256: 8aa15be01223efd35d4751edafcce30196e10e0d86451af5fd725ef7d312548e
---

# [Hierarchy](Unity.Hierarchy.Hierarchy.md).GetOrCreatePropertyUnmanaged

## Declaration

```csharp
public HierarchyPropertyUnmanaged<T> GetOrCreatePropertyUnmanaged(string name,
Unity.Hierarchy.HierarchyPropertyStorageType type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The property name. |
| type | The storage type for the property. |

### Returns

**HierarchyPropertyUnmanaged<T>**
The property accessor.

### Description

Creates an unmanaged property with a specified name.

The result of this method should be stored and reused to avoid the costly lookup by name.
