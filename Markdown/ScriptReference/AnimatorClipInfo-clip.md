---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorClipInfo-clip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorClipInfo-clip.html"
source_sha256: 14e98b96dd4015c23b70599c3b8f23417e77fe812912e829fe098855ceae3b67
---

# [AnimatorClipInfo](AnimatorClipInfo.md).clip

## Declaration

```csharp
public AnimationClip clip;
```

### Description

Returns the animation clip played by the Animator.

```csharp
//Create a GameObject and attach an Animator component (Click the Add Component button in the Inspector of the GameObject and go to Miscellaneous>Animator). Set up the Animator how you would like.
//Attach this script to the GameObject

//This script outputs the current clip from the Animator to the console

using UnityEngine;

public class Example : MonoBehaviour
{
    Animator m_Animator;
    AnimatorClipInfo[] m_AnimatorClipInfo;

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
