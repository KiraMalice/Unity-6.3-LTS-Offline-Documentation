---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-includeLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-includeLayers.html"
source_sha256: a40c8ae73c0445d9c2051391123a3d8b55d7a3f69dd647eaec5418404fcffdec
---

# [ArticulationBody](ArticulationBody.md).includeLayers

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public LayerMask includeLayers;
```

### Description

The additional layers that all [Collider](Collider.md)s attached to this [ArticulationBody](ArticulationBody.md) should include when deciding if a the [Collider](Collider.md) can come into contact with another [Collider](Collider.md).

The Layer Collision Matrix defines which layers can contact other layers. Use this property to specify additional layers that all [Collider](Collider.md)s attached to this [ArticulationBody](ArticulationBody.md) instance can contact.  
  
**NOTE**: Layers can be included or excluded differently depending on the settings of each [Collider](Collider.md) instance. As such, there could be a conflicting decision for whether two [Collider](Collider.md) instances can come into contact with each other. To learn how Unity decides this, see [Collider.layerOverridePriority](Collider-layerOverridePriority.md).  
  
Additional resources: [Collider.excludeLayers](Collider-excludeLayers.md), [ArticulationBody.excludeLayers](ArticulationBody-excludeLayers.md), [Rigidbody.includeLayers](Rigidbody-includeLayers.md), [Rigidbody.excludeLayers](Rigidbody-excludeLayers.md).
