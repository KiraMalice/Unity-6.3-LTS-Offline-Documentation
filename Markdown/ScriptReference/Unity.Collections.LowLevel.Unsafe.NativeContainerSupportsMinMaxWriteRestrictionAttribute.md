---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeContainerSupportsMinMaxWriteRestrictionAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeContainerSupportsMinMaxWriteRestrictionAttribute.html"
source_sha256: 6d44b7e115ed9d8001de590f3c2705527a93057c3ee2c3fb42e30f903d65613c
---

# NativeContainerSupportsMinMaxWriteRestrictionAttribute

class in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Indicates that a native container type can restrict its writable ranges to be between a min and a max index.

You must mark your native container type with this attribute to write to an instance of the container type in an IJobParallelFor job. IJobParallelFor
jobs use this write restriction to make sure that each parallel job instance only writes to its assigned range in the native container.   
  
To support the min-max write restriction, your native container type must have the members `int m_Length`, `int m_MinIndex`, and `int m_MaxIndex` in that order with no
other members between them. The container must also throw an exception for writes outside the min/max range.  
  
\*\*Note:\*\* You can relax the parallel writing restriction for any native container instance using the NativeDisableParallelForRestriction attribute. However, that also removes
any checks to prevent parallel job instances from overwriting the same elements in the container.

```csharp
        private readonly int m_Length;
#if ENABLE_UNITY_COLLECTIONS_CHECKS
        private readonly int m_MinIndex;
        private readonly int m_MaxIndex;
#endif
```
