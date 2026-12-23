---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-excludeLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-excludeLayers.html"
source_sha256: 650fcc5075843cfc600320926ed59ac95e8f6dbc58ca8b3b69b04bbfd2f4ac3e
---

# [Rigidbody](Rigidbody.md).excludeLayers

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public LayerMask excludeLayers;
```

### Description

The additional layers that all [Collider](Collider.md)s attached to this [Rigidbody](Rigidbody.md) should exclude when deciding if the [Collider](Collider.md) can come into contact with another [Collider](Collider.md).

The Layer Collision Matrix defines which layers can and cannot contact other layers. Use this property to specify additional layers that all [Collider](Collider.md)s attached to this [Rigidbody](Rigidbody.md) instance can't contact.  
  
When deciding which layers can contact each other, the Layer Collision Matrix first includes layers, then excludes layers. If a layer is set to be included and excluded, it is excluded.  
  
**NOTE**: Layers can be included or excluded differently depending on the settings of each [Collider](Collider.md) instance. As such, there could be a conflicting decision for whether two [Collider](Collider.md) instances can come into contact with each other. To learn how Unity decides this, see [Collider.layerOverridePriority](Collider-layerOverridePriority.md).  
  
Additional resources: [Collider.includeLayers](Collider-includeLayers.md), [Rigidbody.includeLayers](Rigidbody-includeLayers.md), [ArticulationBody.includeLayers](ArticulationBody-includeLayers.md), [ArticulationBody.excludeLayers](ArticulationBody-excludeLayers.md).
