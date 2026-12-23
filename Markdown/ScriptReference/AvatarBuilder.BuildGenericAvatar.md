---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AvatarBuilder.BuildGenericAvatar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AvatarBuilder.BuildGenericAvatar.html"
source_sha256: ffe5343850ca3f66db2f5ed342c9ccfcb775d90bbc7a52c47a77be23e26acee5
---

# [AvatarBuilder](AvatarBuilder.md).BuildGenericAvatar

## Declaration

```csharp
public static Avatar BuildGenericAvatar(GameObject go,
string rootMotionTransformName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | Root object of your transform hierarchy. |
| rootMotionTransformName | Transform name of the root motion transform. If empty no root motion is defined and you must take care of avatar movement yourself. |

### Description

Create a new generic avatar.

All transforms under the root game object will be part of this generic avatar.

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
