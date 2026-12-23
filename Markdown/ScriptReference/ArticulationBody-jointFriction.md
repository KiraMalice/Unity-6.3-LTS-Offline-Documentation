---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody-jointFriction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody-jointFriction.html"
source_sha256: 899743944ef4573c41181b8325eaec32a7cdd8e1cf119a8cd31ee2a279f1ff00
---

# [ArticulationBody](ArticulationBody.md).jointFriction

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public float jointFriction;
```

### Description

Allows you to specify the amount of friction that is applied as a result of the parent body moving relative to this body.

This works alongside drive damping, linear damping and angular damping. The joint friction is proportional to the suspended load of the joint.
  
Unit of measurement - 1/s.
