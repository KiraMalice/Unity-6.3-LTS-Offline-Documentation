---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterJoint-swing2Limit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterJoint-swing2Limit.html"
source_sha256: 5935190dd6c1116eb356ef918e83a45897700ebe7ae0086cb8e3dfb9e29e33aa
---

# [CharacterJoint](CharacterJoint.md).swing2Limit

[Switch to Manual](../Manual/class-CharacterJoint.md "Go to CharacterJoint Component in the Manual")

## Declaration

```csharp
public SoftJointLimit swing2Limit;
```

### Description

The angular limit of rotation (in degrees) around the primary axis of the character joint.

The limit is symmetric. Thus a value of eg. 30 will limit the rotation between -30 and +30 degrees.
The limit is relative to the angle the two rigidbodies started the simulation out with.
