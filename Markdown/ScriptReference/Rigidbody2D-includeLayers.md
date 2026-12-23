---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-includeLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-includeLayers.html"
source_sha256: 4f1dd94cf546dc20fbdb7b97bdad1c1142b04d825258a36f6474304a1c8641b1
---

# [Rigidbody2D](Rigidbody2D.md).includeLayers

## Declaration

```csharp
public LayerMask includeLayers;
```

### Description

The additional Layers that all [Collider2D](Collider2D.md) attached to this [Rigidbody2D](Rigidbody2D.md) should include when deciding if a contact with another [Collider2D](Collider2D.md) should happen or not.

The Layer Collision Matrix defines which Layers can and cannot contact other Layers. This property allows you to specify additional Layers that all [Collider2D](Collider2D.md) attached to this [Rigidbody2D](Rigidbody2D.md) instance can contact.  
  
**NOTE**: Because Layers can be included or excluded differently depending on the settings of each [Collider2D](Collider2D.md) instance, there is the potential for a conflicting decision for whether contact should happen or not when two [Collider2D](Collider2D.md) instances come into contact with each other. You can find the detailed rules for how Unity arbitrates this decision in the [Collider2D.layerOverridePriority](Collider2D-layerOverridePriority.md) documentation.  
  
Additional resources: [Rigidbody2D.excludeLayers](Rigidbody2D-excludeLayers.md), [Collider2D.includeLayers](Collider2D-includeLayers.md) & [Collider2D.excludeLayers](Collider2D-excludeLayers.md).
