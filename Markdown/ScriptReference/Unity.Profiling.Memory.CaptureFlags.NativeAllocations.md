---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.Memory.CaptureFlags.NativeAllocations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.Memory.CaptureFlags.NativeAllocations.html"
source_sha256: 29965f034c16126a1c19a82a07ca6bde9ccdda22d274198d1b5eed3267f080d2
---

# [CaptureFlags](Unity.Profiling.Memory.CaptureFlags.md).NativeAllocations

## Declaration

```csharp

```

### Description

Specifies that the Native Memory used by any Native Allocation made by Unity should be captured.

This information allows the Memory Profiler to show not just the native size of Unity Objects, but also their graphics sizes. Additionally, this also includes information on native memory used by Unity's different subsystems, allocations made via [UnsafeUtility.Malloc](Unity.Collections.LowLevel.Unsafe.UnsafeUtility.Malloc.md), NativeArray\_1 or other native collections, as well as how much memory is used by Unity's different [native allocators](../Manual/performance-native-allocators.md) and how much is just reserved. Without this flag, there will be no data recorded for [CaptureFlags.NativeAllocationSites](Unity.Profiling.Memory.CaptureFlags.NativeAllocationSites.md) or [CaptureFlags.NativeStackTraces](Unity.Profiling.Memory.CaptureFlags.NativeStackTraces.md) either as it is reported in relation to each native alloation.  
  
 Corresponds to the NativeAllocations, NativeMemoryRegions, NativeRootReferences, and NativeMemoryLabels fields in a Memory Snapshot.
