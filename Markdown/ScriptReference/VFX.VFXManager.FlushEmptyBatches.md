---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXManager.FlushEmptyBatches.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXManager.FlushEmptyBatches.html"
source_sha256: 7671aaae922c6cde4256616bacbd34adb85316e65295214c80910c944c472143
---

# [VFXManager](VFX.VFXManager.md).FlushEmptyBatches

## Declaration

```csharp
public static void FlushEmptyBatches();
```

### Description

Deallocates all empty batches used in the VFX runtime.

Unity automatically keeps empty batches to reuse. This uses additional memory to avoid multiple allocations or deallocations.
Use this function to force Unity to deallocate empty batches and reclaim memory.  
  
Note: You can configure the amount of time empty batches are kept around in the VFX Project Settings.
