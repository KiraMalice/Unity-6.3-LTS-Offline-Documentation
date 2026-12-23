---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider-includeLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider-includeLayers.html"
source_sha256: 88d1496963e706e097db20efcd2dca77f0cdd05a844ce32db4f79884aa2a24fc
---

# [Collider](Collider.md).includeLayers

## Declaration

```csharp
public LayerMask includeLayers;
```

### Description

The additional layers that this [Collider](Collider.md) should include when deciding if the [Collider](Collider.md) can contact another [Collider](Collider.md).

The Layer Collision Matrix defines which layers can contact other layers. Use this property to specify additional layers that this specific [Collider](Collider.md) instance can contact.  
  
**NOTE**: Layers can be included or excluded differently depending on the settings of each [Collider](Collider.md) instance. As such, there could be a conflicting decision for whether two [Collider](Collider.md) instances can come into contact with each other. To learn how Unity decides this, see [Collider.layerOverridePriority](Collider-layerOverridePriority.md).  
  
Additional resources: [Collider.excludeLayers](Collider-excludeLayers.md), [Rigidbody.includeLayers](Rigidbody-includeLayers.md), [Rigidbody.excludeLayers](Rigidbody-excludeLayers.md), [ArticulationBody.includeLayers](ArticulationBody-includeLayers.md), [ArticulationBody.excludeLayers](ArticulationBody-excludeLayers.md).
