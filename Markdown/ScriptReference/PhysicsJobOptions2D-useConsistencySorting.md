---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsJobOptions2D-useConsistencySorting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsJobOptions2D-useConsistencySorting.html"
source_sha256: fd6e094f24dd29ed84fa817f8d46dac6a8966456d52e906ce92d46df0caecb03
---

# [PhysicsJobOptions2D](PhysicsJobOptions2D.md).useConsistencySorting

## Declaration

```csharp
public bool useConsistencySorting;
```

### Description

Should physics simulation sort multi-threaded results to maintain processing order consistency?

When executing simulation steps on multiple CPU threads, separate batches of data are produced. Processing these separate batches reduces determinism in processing order, although produces faster results. If maintaining a consistent processing order becomes important to the simulation, then set this option to true. However, this involves sorting results, which can reduce overall performance.
