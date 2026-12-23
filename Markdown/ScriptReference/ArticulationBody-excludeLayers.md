---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-excludeLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-excludeLayers.html"
source_sha256: b83e03118ef2a09341e677b45b9a64eb508c044d4063972cefa1500213686239
---

# [ArticulationBody](ArticulationBody.md).excludeLayers

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public LayerMask excludeLayers;
```

### Description

The additional layers that all [Collider](Collider.md)s attached to this [ArticulationBody](ArticulationBody.md) should exclude when deciding if the [Collider](Collider.md) can come into contact with another [Collider](Collider.md).

The Layer Collision Matrix defines which layers can contact other layers. Use this property to specify additional layers that all [Collider](Collider.md)s attached to this [ArticulationBody](ArticulationBody.md) instance can't contact.  
  
When deciding which layers can contact each other, the Layer Collision Matrix first includes layers, then excludes layers. If a layer is set to be included and excluded, it is excluded.  
  
**NOTE**: Layers can be included or excluded differently depending on the settings of each [Collider](Collider.md) instance. As such, there could be a conflicting decision for whether two [Collider](Collider.md) instances can come into contact with each other. To learn how Unity decides this, see [Collider.layerOverridePriority](Collider-layerOverridePriority.md).  
  
Additional resources: [Collider.includeLayers](Collider-includeLayers.md), [ArticulationBody.includeLayers](ArticulationBody-includeLayers.md), [Rigidbody.includeLayers](Rigidbody-includeLayers.md), [Rigidbody.excludeLayers](Rigidbody-excludeLayers.md).
