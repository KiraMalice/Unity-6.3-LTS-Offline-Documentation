---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MemoryProfiler.PackedMemorySnapshot-managedHeapSections.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MemoryProfiler.PackedMemorySnapshot-managedHeapSections.html"
source_sha256: 84210f7fc362af3bff4caa390cab15661553e0aa4b7ea17179d906bfd2f10511
---

**Method group is Obsolete**

# [PackedMemorySnapshot](MemoryProfiler.PackedMemorySnapshot.md).managedHeapSections

## Declaration

```csharp
Obsolete 

public MemorySection[] managedHeapSections;
```

### Description

Array of actual managed heap memory sections.

A PackedMemorySnapshot actually contains the raw bytes from the managed memory, with the intent of having these bytes analyzed. A managed heap can contain of multiple sections, as it grows dynamically on demand.
