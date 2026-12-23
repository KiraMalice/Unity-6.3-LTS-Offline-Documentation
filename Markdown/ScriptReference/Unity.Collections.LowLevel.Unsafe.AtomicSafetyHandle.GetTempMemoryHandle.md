---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetTempMemoryHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.GetTempMemoryHandle.html"
source_sha256: b1535125de731b7c845cead29b46c9a2dba370482ffeb8f873af90b42d7a3e03
---

# [AtomicSafetyHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.md).GetTempMemoryHandle

## Declaration

```csharp
public static Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle GetTempMemoryHandle();
```

### Returns

**AtomicSafetyHandle**
The AtomicSafetyHandle for temporary memory allocations in the current scope.

### Description

Gets an AtomicSafetyHandle for the temporary memory allocations in a temporary memory scope.

The temporary safety handle is invalidated when the temporary memory is freed. This happens when the active temporary memory scope exists, which happens at least once per frame.
Don't manually call Release on this AtomicSafetyHandle.  
  
Additional resources: [AtomicSafetyHandle.IsTempMemoryHandle](Unity.Collections.LowLevel.Unsafe.AtomicSafetyHandle.IsTempMemoryHandle.md).
