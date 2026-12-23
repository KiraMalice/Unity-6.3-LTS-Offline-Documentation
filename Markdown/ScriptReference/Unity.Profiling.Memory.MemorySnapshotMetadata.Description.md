---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.Memory.MemorySnapshotMetadata.Description.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.Memory.MemorySnapshotMetadata.Description.html"
source_sha256: 96fa705a2f08c88925c68e7605cc2ded7b11bf6411d83fb69087882f75f0fa80
---

# [MemorySnapshotMetadata](Unity.Profiling.Memory.MemorySnapshotMetadata.md).Description

## Declaration

```csharp
public string Description;
```

### Description

User defined metadata that provides a description for the memory snapshot.

This propery provides a free form text input method to extend the memory snapshot with extra information such as the context in which the snapshot was taken.

```csharp
using System;
using UnityEngine;
using Unity.Profiling.Memory;

public class MemoryProfilerExample : MonoBehaviour
{
    public string levelName = "Default Level Name";

    void Start()
    {
        MemoryProfiler.CreatingMetadata += CreateMetadata;
    }

    void CreateMetadata(MemorySnapshotMetadata metadata)
    {
        metadata.Description = $"This Memory Snapshot capture started at {DateTime.Now} in level {levelName}.";
    }

    void OnDestroy()
    {
        MemoryProfiler.CreatingMetadata -= CreateMetadata;
    }
}
```
