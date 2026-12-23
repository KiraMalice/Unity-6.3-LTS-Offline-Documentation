---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-rightFeetBottomHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-rightFeetBottomHeight.html"
source_sha256: 7ff0f9663248e3dc4fe0827f6363560614327d475cf8a0bf5039a489907c4999
---

# [Animator](Animator.md).rightFeetBottomHeight

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public float rightFeetBottomHeight;
```

### Description

Get right foot bottom height.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Animator animator;

    void Start()
    {
        animator = GetComponent<Animator>();
    }

    void LateUpdate()
    {
        if (animator)
        {
            Vector3 rightFootT = animator.GetIKPosition(AvatarIKGoal.RightFoot);
            Quaternion rightFootQ = animator.GetIKRotation(AvatarIKGoal.RightFoot);

            Vector3 rightFootH = new Vector3(0, -animator.rightFeetBottomHeight, 0);

            Vector3 pos = rightFootT + rightFootQ * rightFootH;
            Debug.Log(pos);
        }
    }
}
```
