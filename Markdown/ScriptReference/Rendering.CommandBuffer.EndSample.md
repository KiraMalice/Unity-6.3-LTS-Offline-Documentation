---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.EndSample.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.EndSample.html"
source_sha256: 0f534aa35e8cbd81b2a62e41df35dd9c1fd17f85752eee58b5824c45c33ab11e
---

# [CommandBuffer](Rendering.CommandBuffer.md).EndSample

## Declaration

```csharp
public void EndSample(string name);
```

## Declaration

```csharp
public void EndSample(Profiling.CustomSampler sampler);
```

## Declaration

```csharp
public void EndSample(Unity.Profiling.ProfilerMarker marker);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the profile information used for sampling. |
| sampler | The CustomSampler that the CommandBuffer uses for sampling. |
| marker | The ProfilerMarker that the CommandBuffer uses for sampling. |

### Description

Adds a command to end profile sampling.

Schedules a performance profiling sample to end when the Command Buffer reaches this point.  
  
 To begin a performance profiling sample, call [CommandBuffer.BeginSample](Rendering.CommandBuffer.BeginSample.md). At the and of the sample, call this method with the same argument as the BeginSample call.
