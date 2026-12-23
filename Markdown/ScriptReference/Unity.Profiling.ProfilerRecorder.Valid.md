---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Profiling.ProfilerRecorder.Valid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Profiling.ProfilerRecorder.Valid.html"
source_sha256: 5e85a86f1abf0232d85ebacbd59123500d8da55b177e4bc85a165f34dc6f529a
---

# [ProfilerRecorder](Unity.Profiling.ProfilerRecorder.md).Valid

## Declaration

```csharp
public bool Valid;
```

### Description

Indicates whether ProfilerRecorder is associated with a valid Profiler marker or counter.

Returns true if ProfilerRecorder is associated with a valid Profiler marker or counter.  
  
False is returned if a ProfilerMarker or ProfilerCounter hasn't been created yet.
Use the Valid property to determine if the sample data can be used.
