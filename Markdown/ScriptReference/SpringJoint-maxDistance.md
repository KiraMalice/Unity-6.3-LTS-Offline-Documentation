---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpringJoint-maxDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpringJoint-maxDistance.html"
source_sha256: 74e1386f721c1088f1c584247bbd067f697b108596e67b8d72a34bc25c6d048d
---

# [SpringJoint](SpringJoint.md).maxDistance

[Switch to Manual](../Manual/class-SpringJoint.md "Go to SpringJoint Component in the Manual")

## Declaration

```csharp
public float maxDistance;
```

### Description

The maximum distance between the bodies relative to their initial distance.

The distanced that will be maintained, will be kept between minDistance and maxDistance.
Both values are relative to the distance between the center of masses when the Scene was first loaded.
