---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.Memory.CaptureFlags.NativeStackTraces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.Memory.CaptureFlags.NativeStackTraces.html"
source_sha256: 3ef3ec8121300332cf7ea2c4a571db0812ea43372dd8d0fd2f4a26b8b6d47b64
---

# [CaptureFlags](Unity.Profiling.Memory.CaptureFlags.md).NativeStackTraces

## Declaration

```csharp

```

### Description

Specifies that Call-Stack Symbols for the Native Call-stack of each Allocation should be collected.

Native Call stacks can only be collected from a build that supports the collection of Native Call-stack information, which currently requires Source Code access.
To be able to connect each allocation to its Call-stack, the [CaptureFlags.NativeAllocationSites](Unity.Profiling.Memory.CaptureFlags.NativeAllocationSites.md) needs to be specified as well.  
  
 Corresponds to the NativeCallstackSymbol field in a Memory Snapshot.
