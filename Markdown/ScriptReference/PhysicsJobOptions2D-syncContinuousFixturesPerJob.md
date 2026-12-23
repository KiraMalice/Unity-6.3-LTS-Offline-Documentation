---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsJobOptions2D-syncContinuousFixturesPerJob.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsJobOptions2D-syncContinuousFixturesPerJob.html"
source_sha256: e8e0c7a810dbf59f7562fbe6a7aab274eaaeb0da2b1be275d5f102ac03b8caff
---

# [PhysicsJobOptions2D](PhysicsJobOptions2D.md).syncContinuousFixturesPerJob

## Declaration

```csharp
public int syncContinuousFixturesPerJob;
```

### Description

Controls the minimum number of fixtures to synchronize in the broadphase during continuous island solving in each simulation job.

For an overview of these properties and advice on how to use them, see [PhysicsJobOptions2D](PhysicsJobOptions2D.md).  
  
The following job profiler names are affected by this property:  
  
• Physics2D.SynchronizeContinuousFixturesJob.
