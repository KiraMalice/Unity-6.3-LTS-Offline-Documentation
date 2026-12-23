---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-startStaticContacts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShapeDefinition-startStaticContacts.html"
source_sha256: c4dcc261ef81e0867f6a346049edd960c2a872834ba457f072f9e1f7b72238d4
---

# [PhysicsShapeDefinition](LowLevelPhysics2D.PhysicsShapeDefinition.md).startStaticContacts

## Declaration

```csharp
public bool startStaticContacts;
```

### Description

Normally shapes on Static bodies don't create contacts when they are added to the world.
This overrides that behavior and causes contact creation.
This significantly slows down Static body creation which can be important when there are many Static shapes.
This is implicitly always true for Triggers, Dynamic bodies and Kinematic bodies.  
  
 See [PhysicsShape.startStaticContacts](LowLevelPhysics2D.PhysicsShape-startStaticContacts.md).
