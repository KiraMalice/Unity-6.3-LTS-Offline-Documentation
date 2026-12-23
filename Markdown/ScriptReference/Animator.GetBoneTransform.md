---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetBoneTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetBoneTransform.html"
source_sha256: 96bc072f677b186bbcc2cd4b4a69e3f694d7fe5706e32f72ea59e4754b837511
---

# [Animator](Animator.md).GetBoneTransform

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public Transform GetBoneTransform(HumanBodyBones humanBoneId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| humanBoneId | The human bone to be queried. See the [HumanBodyBones](HumanBodyBones.md) enum for a list of possible values. |

### Returns

**Transform**
Returns the [Transform](Transform.md) mapped to the human bone. Returns null if the human bone has no [Transform](Transform.md).

### Description

Retrieves the [Transform](Transform.md) mapped to a human bone based on its id.

Throws **InvalidOperationException** when Animator.avatar is *null*.  
  
Throws **InvalidOperationException** when Animator.avatar is not a valid avatar.  
  
Throws **InvalidOperationException** when Animator.avatar is not a Humanoid avatar.  
  
Throws **IndexOutOfRangeException** when humanBoneId is not between 0 and HumanBodyBones.LastBone.
