---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-leftFeetBottomHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-leftFeetBottomHeight.html"
source_sha256: 6d4cd779d73e470ca3e099982070d32cbff938e46dbfea222f1abd356b998c5c
---

# [Animator](Animator.md).leftFeetBottomHeight

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public float leftFeetBottomHeight;
```

### Description

Get left foot bottom height.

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
            Vector3 leftFootT = animator.GetIKPosition(AvatarIKGoal.LeftFoot);
            Quaternion leftFootQ = animator.GetIKRotation(AvatarIKGoal.LeftFoot);

            Vector3 leftFootH = new Vector3(0, -animator.leftFeetBottomHeight, 0);

            Vector3 pos = leftFootT + leftFootQ * leftFootH;
            Debug.Log(pos);
        }
    }
}
```
