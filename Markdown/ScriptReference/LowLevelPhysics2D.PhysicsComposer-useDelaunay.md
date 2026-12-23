---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsComposer-useDelaunay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsComposer-useDelaunay.html"
source_sha256: 866d9694a56bf117dc10dd0a49330232fca51f952b8782761b064a67c39e7962
---

# [PhysicsComposer](LowLevelPhysics2D.PhysicsComposer.md).useDelaunay

## Declaration

```csharp
public bool useDelaunay;
```

### Description

Get/Set if Delaunay tessellation is to be used.
Delaunay tessellation is enabled by default and produces far superior results.
When Delaunay tessellation is disabled, curved areas can produce invalid geometry which is rejected therefore increase the rejectedGeometryCount.
