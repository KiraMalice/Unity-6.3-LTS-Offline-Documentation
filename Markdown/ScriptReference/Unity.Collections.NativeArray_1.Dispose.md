---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.NativeArray_1.Dispose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.NativeArray_1.Dispose.html"
source_sha256: 405caadf36c67b3315ec11711c79f4852b8d41b457a3e92c73f074e17af4c31a
---

# [NativeArray<T0>](Unity.Collections.NativeArray_1.md).Dispose

## Declaration

```csharp
public void Dispose();
```

### Description

Disposes a [NativeArray<T0>](Unity.Collections.NativeArray_1.md).

This methods disposes the memory owned by a [NativeArray<T0>](Unity.Collections.NativeArray_1.md). The behavior of this methods depends on the
[Allocator](Unity.Collections.Allocator.md) used when the NativeArray was created.

---

## Declaration

```csharp
public Unity.Jobs.JobHandle Dispose(Unity.Jobs.JobHandle inputDeps);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inputDeps | The dependency of the new job. |

### Returns

**JobHandle**
The [JobHandle](Unity.Jobs.JobHandle.md)] of the new job. The job depends upon `inputDeps` and releases all resources (memory and safety handles)
of the [NativeArray<T0>](Unity.Collections.NativeArray_1.md).

### Description

Creates and schedules a job that releases all resources (memory and safety handles) of a [NativeArray<T0>](Unity.Collections.NativeArray_1.md).
