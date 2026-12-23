---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpringJoint-minDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpringJoint-minDistance.html"
source_sha256: 5481039ea5855d58a5a1327272c6040e404347533aa31eb7788ac80944502897
---

# [SpringJoint](SpringJoint.md).minDistance

[Switch to Manual](../Manual/class-SpringJoint.md "Go to SpringJoint Component in the Manual")

## Declaration

```csharp
public float minDistance;
```

### Description

The minimum distance between the bodies relative to their initial distance.

The distanced that will be maintained, will be kept between minDistance and maxDistance.
Both values are relative to the distance between the center of masses when the Scene was first loaded.
