---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsJobOptions2D-syncDiscreteFixturesPerJob.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsJobOptions2D-syncDiscreteFixturesPerJob.html"
source_sha256: 185ae27f46e2955d2f50223ac1d5d0de02a927fe09034568d670ec1d134e1623
---

# [PhysicsJobOptions2D](PhysicsJobOptions2D.md).syncDiscreteFixturesPerJob

## Declaration

```csharp
public int syncDiscreteFixturesPerJob;
```

### Description

Controls the minimum number of fixtures to synchronize in the broadphase during discrete island solving in each simulation job.

For an overview of these properties and advice on how to use them, see [PhysicsJobOptions2D](PhysicsJobOptions2D.md).  
  
The following job profiler names are affected by this property:  
  
• Physics2D.SynchronizeFixturesJob.
