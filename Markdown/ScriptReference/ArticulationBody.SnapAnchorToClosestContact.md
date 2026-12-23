---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.SnapAnchorToClosestContact.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.SnapAnchorToClosestContact.html"
source_sha256: 41b0d67f7707208bf075cf6e0313d45915eef7c48648beb16982f290b08ffdd7
---

# [ArticulationBody](ArticulationBody.md).SnapAnchorToClosestContact

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public void SnapAnchorToClosestContact();
```

### Description

Snap the anchor to the closest contact between the connected bodies.

Computes the point on the surface of this body closest to the center of mass of the parent body and sets the anchor to it. If ArticulationBody.computeParentAnchor is set, the parent anchor will be updated accordingly too.  
  
Note that, usually, local zero is not a great default position of the anchor in case the connected bodies have colliders attached, because the joint is likely to be trying to push the bodies into each other then. To address that, this function picks a reasonable default location of the anchors that will work with many articulations.
