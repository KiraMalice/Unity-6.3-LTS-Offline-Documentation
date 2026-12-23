---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Profiling.Memory.Experimental.PackedMemorySnapshot-managedHeapSections.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Profiling.Memory.Experimental.PackedMemorySnapshot-managedHeapSections.html"
source_sha256: e2d7fc5443fdc9347ec911fb12ffbc69380673d963976e99f3251daea8b8072b
---

**Method group is Obsolete**

**Experimental**: this API is experimental and might be changed or removed in the future.

# [PackedMemorySnapshot](Profiling.Memory.Experimental.PackedMemorySnapshot.md).managedHeapSections

## Declaration

```csharp
Obsolete 

public ManagedMemorySectionEntries managedHeapSections;
```

### Description

Array of actual managed heap memory sections.

A PackedMemorySnapshot actually contains the raw bytes from the managed memory, with the intent of having these bytes analyzed. A managed heap can contain of multiple sections, as it grows dynamically on demand.
