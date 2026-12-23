---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-useVirtualParticles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-useVirtualParticles.html"
source_sha256: ef0e1236b8f9ed07813b788187119f7cd7aebb63bc743f0d394042b42fd48951
---

# [Cloth](Cloth.md).useVirtualParticles

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public float useVirtualParticles;
```

### Description

Add one virtual particle per triangle to improve collision stability.

Virtual particles provide a way of improving cloth collision without increasing the cloth resolution. They are called 'virtual' particles because they only exist during the collision processing stage and do not have their position, velocity or mass explicitly stored like regular particles, they can be thought of as providing additional samples on the collision surface.
