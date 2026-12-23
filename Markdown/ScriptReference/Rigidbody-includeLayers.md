---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-includeLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-includeLayers.html"
source_sha256: 7171ae87b63958202e3b0a037e4f328023d187c5d787d21752d3add416531cf0
---

# [Rigidbody](Rigidbody.md).includeLayers

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public LayerMask includeLayers;
```

### Description

The additional layers that all [Collider](Collider.md)s attached to this [Rigidbody](Rigidbody.md) should include when deciding if the [Collider](Collider.md) can come into contact with another [Collider](Collider.md).

The Layer Collision Matrix defines which layers can contact other layers. Use this property to specify additional layers that all [Collider](Collider.md)s attached to this [Rigidbody](Rigidbody.md) instance can contact.  
  
**NOTE**: Layers can be included or excluded differently depending on the settings of each [Collider](Collider.md) instance. As such, there could be a conflicting decision for whether two [Collider](Collider.md) instances can come into contact with each other. To learn how Unity decides this, see [Collider.layerOverridePriority](Collider-layerOverridePriority.md).  
  
Additional resources: [Collider.excludeLayers](Collider-excludeLayers.md), [Rigidbody.excludeLayers](Rigidbody-excludeLayers.md), [ArticulationBody.includeLayers](ArticulationBody-includeLayers.md), [ArticulationBody.excludeLayers](ArticulationBody-excludeLayers.md).
