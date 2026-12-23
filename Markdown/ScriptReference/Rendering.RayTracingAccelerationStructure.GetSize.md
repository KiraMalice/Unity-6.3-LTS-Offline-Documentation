---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.GetSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.GetSize.html"
source_sha256: 4f9d015bdc3ba1cbeebc2956897b6a3f6d580f7c7d23ad2f5b6c4789336c9035
---

# [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).GetSize

## Declaration

```csharp
public ulong GetSize();
```

### Returns

**ulong**
The total size of the acceleration structure in GPU memory in bytes.

### Description

Returns the total size of this RayTracingAccelerationStructure in GPU memory in bytes.

Building the acceleration structure prior to this call is not required.
