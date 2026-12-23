---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape.GetTriggerVisitors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape.GetTriggerVisitors.html"
source_sha256: 18382409370a4e0c38a333f90ba95ba809690e03fd0648538e84b46804e48719
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).GetTriggerVisitors

## Declaration

```csharp
public NativeArray<PhysicsShape> GetTriggerVisitors(Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| allocator | The memory allocator to use for the results. This can only be [Allocator.Temp](Unity.Collections.Allocator.Temp.md), [Allocator.TempJob](Unity.Collections.Allocator.TempJob.md) or [Allocator.Persistent](Unity.Collections.Allocator.Persistent.md). |

### Returns

**NativeArray<PhysicsShape>**
The trigger visitors for this shape. This NativeArray must be disposed of after use otherwise leaks will occur. The exception to this is if the array is empty.

### Description

Get all the trigger visitors for this shape. The shape must be a trigger, if not, no visitors will be returned.
