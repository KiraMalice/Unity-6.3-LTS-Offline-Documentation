---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterJoint-swing1Limit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterJoint-swing1Limit.html"
source_sha256: d08712c6671316b7c7f955d019eb662621b5fa411664398a1530e253775487fd
---

# [CharacterJoint](CharacterJoint.md).swing1Limit

[Switch to Manual](../Manual/class-CharacterJoint.md "Go to CharacterJoint Component in the Manual")

## Declaration

```csharp
public SoftJointLimit swing1Limit;
```

### Description

The angular limit of rotation (in degrees) around the primary axis of the character joint.

The limit is symmetric. For example, a value of 30 will limit the rotation between -30 and +30 degrees.
The limit is relative to the angle the two rigidbodies started the simulation out with.
