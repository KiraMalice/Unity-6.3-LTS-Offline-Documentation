---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsJobOptions2D-useMultithreading.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsJobOptions2D-useMultithreading.html"
source_sha256: 9748625af340c81142ede14c660d81144726ec6fbcab26d0542421dd4bb0771f
---

# [PhysicsJobOptions2D](PhysicsJobOptions2D.md).useMultithreading

## Declaration

```csharp
public bool useMultithreading;
```

### Description

Should physics simulation use multithreading?

Turning on multithreading executes the simulation steps using the job system, and uses the options in [PhysicsJobOptions2D](PhysicsJobOptions2D.md) to control how to achieve that. Turning off multithreading executes the simulation only on the main thread, and does not use the options in [PhysicsJobOptions2D](PhysicsJobOptions2D.md).
