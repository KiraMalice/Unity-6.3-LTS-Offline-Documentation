---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorClipInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorClipInfo.html"
source_sha256: 324fe304175209e847d1b111882f88f42c6523b9d213d2f2e2c95f66a1b33528
---

# AnimatorClipInfo

struct in
UnityEngine

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Information about clip being played and blended by the Animator.

Additional resources: [Animator.GetCurrentAnimatorClipInfo](Animator.GetCurrentAnimatorClipInfo.md) and [Animator.GetNextAnimatorClipInfo](Animator.GetNextAnimatorClipInfo.md).

```csharp
//Create a GameObject and attach an Animator component (Click the Add Component button in the Inspector of the GameObject and go to Miscellaneous>Animator). Set up the Animator how you would like.
//Attach this script to the GameObject

//This script outputs the current clip from the Animator to the console
using UnityEngine;

public class AnimationClipInfoClipExample : MonoBehaviour
{
    Animator m_Animator;
    AnimatorClipInfo[] m_AnimatorClipInfo;

    // Use this for initialization
    void Start()
    {
        //Fetch the Animator component from the GameObject
        m_Animator = GetComponent<Animator>();
        //Get the animator clip information from the Animator Controller
        m_AnimatorClipInfo = m_Animator.GetCurrentAnimatorClipInfo(0);
        //Output the name of the starting clip
        Debug.Log("Starting clip : " + m_AnimatorClipInfo[0].clip);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [clip](AnimatorClipInfo-clip.md) | Returns the animation clip played by the Animator. |
| [weight](AnimatorClipInfo-weight.md) | Returns the blending weight used by the Animator to blend this clip. |
