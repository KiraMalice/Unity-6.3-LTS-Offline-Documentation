---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.SetBoneLocalRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.SetBoneLocalRotation.html"
source_sha256: 0bd975c12a8431a86f4e2eff23aaf803292dd9a119cca5ef472c1d1c2296ebbd
---

# [Animator](Animator.md).SetBoneLocalRotation

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void SetBoneLocalRotation(HumanBodyBones humanBoneId,
Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| humanBoneId | The human bone Id. |
| rotation | The local rotation. |

### Description

Sets local rotation of a human bone during a IK pass.

Can be used to create rotation IK goals for any human bone. Ex: Control lower and upper body independantly by setting Hips and Spine local rotation during an IK pass.
