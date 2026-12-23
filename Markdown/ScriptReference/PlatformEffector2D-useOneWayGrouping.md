---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlatformEffector2D-useOneWayGrouping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlatformEffector2D-useOneWayGrouping.html"
source_sha256: 4cb6d58860c64c2e4b5196ca4a591763aaeafab1195c97441ffe2b3bb43611e9
---

# [PlatformEffector2D](PlatformEffector2D.md).useOneWayGrouping

## Declaration

```csharp
public bool useOneWayGrouping;
```

### Description

Ensures that all contacts controlled by the one-way behaviour act the same.

When using the [oneWay](PlatformEffector2D-oneWay.md) behaviour, each individual collider that comes into contact with the [PlatformEffector2D](PlatformEffector2D.md) is checked to see if it should be disabled or not by comparing its collision normal to the [surfaceArc](PlatformEffector2D-surfaceArc.md). Working on each individual collider like this can cause problems on objects that are comprised of multiple colliders.  
  
If an object is comprised of many colliders and one of them has a contact disabled due to the one-way behaviour then it may be preferable to do the same for all colliders on the same object should they come into contact with the same [PlatformEffector2D](PlatformEffector2D.md). To do this, set the [useOneWayGrouping](PlatformEffector2D-useOneWayGrouping.md) to true. When you do this, all colliders essentially act as one, all following each other with regards to the one-way behaviour.  
  
When the [useOneWayGrouping](PlatformEffector2D-useOneWayGrouping.md) is not enabled, an object comprised of multiple colliders could end up in a situation where it has one collider contact disabled by passing through the one-way platform, but have others not able to pass through.  
  
Additional resources: [useOneWay](PlatformEffector2D-useOneWay.md).
