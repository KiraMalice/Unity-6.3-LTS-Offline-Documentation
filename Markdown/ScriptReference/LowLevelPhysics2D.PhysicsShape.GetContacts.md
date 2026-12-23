---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.GetContacts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.GetContacts.html"
source_sha256: 51fad4ad8dc747d1f67a194019fe2d43ac3257debd66e1767be884b5ca7b2658
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).GetContacts

## Declaration

```csharp
public NativeArray<Contact> GetContacts(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<Contact>**
The touching contacts this shape is currently participating in. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Get all the touching contacts this shape is currently participating in.
