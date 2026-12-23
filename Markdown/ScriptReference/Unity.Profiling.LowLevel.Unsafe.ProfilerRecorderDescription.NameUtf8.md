---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.NameUtf8.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.NameUtf8.html"
source_sha256: 22559f4c07a9c461dbde829fa1a92e5deeccc4c95b0bab96329775db063dae18
---

# [ProfilerRecorderDescription](Unity.Profiling.LowLevel.Unsafe.ProfilerRecorderDescription.md).NameUtf8

## Declaration

```csharp
public byte* NameUtf8;
```

### Description

The name of the Profiler metric as a pointer to UTF-8 byte array.

The name points to the unmanaged null-terminated string which is valid for the whole application lifetime.
