---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider-excludeLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider-excludeLayers.html"
source_sha256: 05e03f26fbf5629ebaaf5a389a70dc784563674461f199c1d8b38d8d5d25896f
---

# [Collider](Collider.md).excludeLayers

## Declaration

```csharp
public LayerMask excludeLayers;
```

### Description

The additional layers that this [Collider](Collider.md) should exclude when deciding if the [Collider](Collider.md) can contact another [Collider](Collider.md).

The Layer Collision Matrix defines which layers can contact other layers. Use this property to specify additional layers that this specific [Collider](Collider.md) instance should not contact.  
  
When deciding which layers can contact each other, the Layer Collision Matrix first includes layers, then excludes layers. If a layer is set to be included and excluded, it is excluded.  
  
**NOTE**: Layers can be included or excluded differently depending on the settings of each [Collider](Collider.md) instance. As such, there could be a conflicting decision for whether two [Collider](Collider.md) instances can come into contact with each other. To learn how Unity decides this, see [Collider.layerOverridePriority](Collider-layerOverridePriority.md).  
  
Additional resources: [Collider.includeLayers](Collider-includeLayers.md), [Rigidbody.includeLayers](Rigidbody-includeLayers.md), [Rigidbody.excludeLayers](Rigidbody-excludeLayers.md), [ArticulationBody.includeLayers](ArticulationBody-includeLayers.md), [ArticulationBody.excludeLayers](ArticulationBody-excludeLayers.md).
