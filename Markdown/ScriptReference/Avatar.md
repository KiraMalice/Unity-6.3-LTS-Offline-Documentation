---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Avatar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Avatar.html"
source_sha256: 1b74f4c3626e9e60b3a278e99b36bc88591ee166ffee2a1ad9faa634503a8b9b
---

# Avatar

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

[Switch to Manual](../Manual/class-Avatar.md "Go to Avatar Component in the Manual")

## Declaration

```csharp

```

### Description

The avatar asset describes the mapping of the character in the [Animator](Animator.md).

Use the [Avatar](Avatar.md) asset on a character with an [Animator](Animator.md) to control how the hierarchy animates.
You must create an [Avatar](Avatar.md) to use with humanoid animation. If there is no [Avatar](Avatar.md) on a character
with generic animation, an [Avatar](Avatar.md) internal to the [Animator](Animator.md) is created instead.
Normally, the [Avatar](Avatar.md) is created by the [ModelImporter](ModelImporter.md), but it can be created manually with [AvatarBuilder](AvatarBuilder.md)
or through the "Build Generic Avatar" menu item of the [Animator](Animator.md) context menu.  
  
**Generic Avatar**  
  
For generic animation, use [AvatarBuilder.BuildGenericAvatar](AvatarBuilder.BuildGenericAvatar.md) to specify what is the root of the animated
hierarchy (This can be nested in the hierarchy of the [Animator](Animator.md)) and the name of the node that holds the
root motion animation.  
  
**Human Avatar**  
  
For humanoid animation, use [AvatarBuilder.BuildHumanAvatar](AvatarBuilder.BuildHumanAvatar.md) to specify what is the root of the animated
hierarchy (this can be nested in the hierarchy of the [Animator](Animator.md)) and the [HumanDescription](HumanDescription.md) that provides
the mapping of transforms to human bones.  
  
Additional resources: [Animator.avatar](Animator-avatar.md), [AvatarBuilder](AvatarBuilder.md), [HumanDescription](HumanDescription.md), [ModelImporter](ModelImporter.md).

```csharp
using UnityEngine;

// This example automatically builds a generic avatar
// for the GameObject it is attached to and assigns it
// to the Animator.
[RequireComponent(typeof(Animator))]
public class GenericAvatarBuilderExample : MonoBehaviour
{
    void Start()
    {
        var animator = GetComponent<Animator>();

        var avatar = AvatarBuilder.BuildGenericAvatar(gameObject, "");
        avatar.name = "RuntimeAvatar";

        animator.avatar = avatar;
    }
}
```

```csharp
using System;
using System.Collections.Generic;
using UnityEngine;

// This example automatically builds a humanoid avatar
// for the GameObject it is attached to and assigns it
// to the Animator.
[RequireComponent(typeof(Animator))]
public class HumanAvatarBuilderExample : MonoBehaviour
{
    [Serializable]
    public struct BoneMapping
    {
        public BoneMapping(HumanBodyBones bone)
        {
            this.bone = bone;
            transform = null;
        }

        public HumanBodyBones bone;
        public Transform transform;
    }

    // Lightweight version of the mapping tool available in
    // the Avatar Mapping tab.
    public BoneMapping[] boneMappings =
    {
        new BoneMapping(HumanBodyBones.Hips),
        new BoneMapping(HumanBodyBones.LeftUpperLeg),
        new BoneMapping(HumanBodyBones.RightUpperLeg),
        new BoneMapping(HumanBodyBones.LeftLowerLeg),
        new BoneMapping(HumanBodyBones.RightLowerLeg),
        new BoneMapping(HumanBodyBones.LeftFoot),
        new BoneMapping(HumanBodyBones.RightFoot),
        new BoneMapping(HumanBodyBones.Spine),
        new BoneMapping(HumanBodyBones.Chest),
        new BoneMapping(HumanBodyBones.Neck),
        new BoneMapping(HumanBodyBones.Head),
        new BoneMapping(HumanBodyBones.LeftShoulder),
        new BoneMapping(HumanBodyBones.RightShoulder),
        new BoneMapping(HumanBodyBones.LeftUpperArm),
        new BoneMapping(HumanBodyBones.RightUpperArm),
        new BoneMapping(HumanBodyBones.LeftLowerArm),
        new BoneMapping(HumanBodyBones.RightLowerArm),
        new BoneMapping(HumanBodyBones.LeftHand),
        new BoneMapping(HumanBodyBones.RightHand),
        new BoneMapping(HumanBodyBones.UpperChest)
    };

    HumanBone[] GetHumanBones()
    {
        var humanBones = new List<HumanBone>();

        string[] boneName = HumanTrait.BoneName;
        foreach (var kvp in boneMappings)
        {
            if (kvp.transform == null)
                continue;

            humanBones.Add(new HumanBone
            {
                humanName = boneName[(int)kvp.bone],
                boneName = kvp.transform.name
            });
        }

        return humanBones.ToArray();
    }

    void Start()
    {
        var animator = GetComponent<Animator>();
        var avatar = AvatarBuilder.BuildHumanAvatar(gameObject, new HumanDescription
        {
            human = GetHumanBones(),
            skeleton = Array.Empty<SkeletonBone>(),
        });
        avatar.name = "RuntimeAvatar";
        animator.avatar = avatar;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [humanDescription](Avatar-humanDescription.md) | Returns the HumanDescription used to create this Avatar. |
| [isHuman](Avatar-isHuman.md) | Return true if this avatar is a valid human avatar. |
| [isValid](Avatar-isValid.md) | Return true if this avatar is a valid mecanim avatar. It can be a generic avatar or a human avatar. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
