---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.BeginSample.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.BeginSample.html"
source_sha256: 8116f51d0ec474d9ab644bd27193ad2ef1194bb4db9a775acf91bda1828ad144
---

# [CommandBuffer](Rendering.CommandBuffer.md).BeginSample

## Declaration

```csharp
public void BeginSample(string name);
```

## Declaration

```csharp
public void BeginSample(Profiling.CustomSampler sampler);
```

## Declaration

```csharp
public void BeginSample(Unity.Profiling.ProfilerMarker marker);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | Name of the profile information used for sampling. |
| sampler | The CustomSampler that the CommandBuffer uses for sampling. |
| marker | The ProfilerMarker that the CommandBuffer uses for sampling. |

### Description

Adds a command to begin profile sampling.

Schedules a performance profiling sample to begin when the Command Buffer reaches this point. This is useful for measuring CPU and GPU time spent by one or more commands in the Command Buffer.  
  
A profiling sample that starts with BeginSample must always end with a call to [CommandBuffer.EndSample](Rendering.CommandBuffer.EndSample.md) with the same argument.
