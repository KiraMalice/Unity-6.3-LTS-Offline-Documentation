---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkeletonBone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkeletonBone.html"
source_sha256: 4901ba449a4d71cab30b3173556544edf64ad168e716d24a50c79dc2ca932eb4
---

# SkeletonBone

struct in
UnityEngine

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Details of the Transform name mapped to the skeleton bone of a model and its default position and rotation in the T-pose.

The skeleton models used in Unity have multiple bones. The [SkeletonBone](SkeletonBone.md) struct has properties that are used to describe the position, rotation and scale of each bone. The bones are not shown. A [MonoBehaviour.OnDrawGizmosSelected](MonoBehaviour.OnDrawGizmosSelected.md) tool can be created to view the skeleton. An array of [SkeletonBone](SkeletonBone.md) positions can be used to make a line model using [Gizmos.DrawLine](Gizmos.DrawLine.md).  
  
An array of [SkeletonBone](SkeletonBone.md)s are used in [HumanDescription.skeleton](HumanDescription-skeleton.md).

### Properties

| Property | Description |
| --- | --- |
| [name](SkeletonBone-name.md) | The name of the Transform mapped to the bone. |
| [position](SkeletonBone-position.md) | The T-pose position of the bone in local space. |
| [rotation](SkeletonBone-rotation.md) | The T-pose rotation of the bone in local space. |
| [scale](SkeletonBone-scale.md) | The T-pose scaling of the bone in local space. |
