---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlatformEffector2D-surfaceArc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlatformEffector2D-surfaceArc.html"
source_sha256: 37cbfe826d9de37e98a52504ec7b9341e28f03b98ec24f824db3956cc0faf699
---

# [PlatformEffector2D](PlatformEffector2D.md).surfaceArc

## Declaration

```csharp
public float surfaceArc;
```

### Description

The angle of an arc that defines the surface of the platform centered of the local 'up' of the effector.

Any collision normal with an angle within this arc is never considered for one-way whereas everything outside this arc is considered for one-way.  
  
The default defines an arc that includes collisions from the local horizontal to the local vertical. If collisions with the local vertical sides are not required then you can reduce the arc by a few degrees.  
  
Setting the arc to its maximum of 360 degrees results in all collision normals being the surface therefore no one-way can occur. Setting the arc to its minimum of 0 degrees results in all collision normals being considered outside the surface therefore everything is considered for the optional one-way behaviour.
