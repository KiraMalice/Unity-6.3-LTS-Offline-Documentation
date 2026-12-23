---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CharacterController-minMoveDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CharacterController-minMoveDistance.html"
source_sha256: a0ae4294035d03913c869842622b41025680339ee464682aa5a22d09b912148d
---

# [CharacterController](CharacterController.md).minMoveDistance

[Switch to Manual](../Manual/class-CharacterController.md "Go to CharacterController Component in the Manual")

## Declaration

```csharp
public float minMoveDistance;
```

### Description

Gets or sets the minimum move distance of the character controller.

If the character tries to move less than this distance, it will not move at all. This can be used to reduce jitter. In most situations this value should be left at 0.
