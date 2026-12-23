---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetCurrentAnimatorStateInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetCurrentAnimatorStateInfo.html"
source_sha256: 175c55e7486c0eb4cba0a084553aa1a2f47c6d1000e2a11ba12834179757feb7
---

# [Animator](Animator.md).GetCurrentAnimatorStateInfo

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public AnimatorStateInfo GetCurrentAnimatorStateInfo(int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerIndex | The layer index. |

### Returns

**AnimatorStateInfo**
An [AnimatorStateInfo](AnimatorStateInfo.md) with the information on the current state.

### Description

Returns an [AnimatorStateInfo](AnimatorStateInfo.md) with the information on the current state.

Fetches the data from the current state in the Animator. Use this to get details from the state, including accessing the state’s speed, length, name and other variables. For gathering information from the clips that the states hold, see [Animator.GetCurrentAnimatorClipInfo](Animator.GetCurrentAnimatorClipInfo.md).

```csharp
//Create a GameObject and attach an Animator component (Click the Add Component button in the Inspector window, go to Miscellaneous>Animator).
//Create an Animator by going to Assets >  Create > Animator Controller. Attach this Controller to the Animator attached to your GameObject
//In the Animator Controller, create a Trigger parameter in the Parameters tab and name it “Jump”. Then create states and transition arrows that use this parameter.

//This script triggers an Animation parameter when you press the space key.

using UnityEngine;

public class Example : MonoBehaviour
{
    Animator m_Animator;
    //Use to output current speed of the state to the screen
    float m_CurrentSpeed;

    void Start()
    {
        //Get the Animator, which you attach to the GameObject you intend to animate.
        m_Animator = gameObject.GetComponent<Animator>();
        //The current speed of the first Animator state
        m_CurrentSpeed = m_Animator.GetCurrentAnimatorStateInfo(0).speed;
    }

    void Update()
    {
        //Press the space bar to tell the Animator to trigger the Jump Animation
        if (Input.GetKeyDown(KeyCode.Space))
        {
            m_Animator.SetTrigger("Jump");
        }

        //When entering the Jump state in the Animator, output the message in the console
        if (m_Animator.GetCurrentAnimatorStateInfo(0).IsName("Jump"))
        {
            Debug.Log("Jumping");
        }
    }

    void OnGUI()
    {
        //Output the first Animation speed to the screen
        GUI.Label(new Rect(25, 25, 200, 20),  "Speed of State : " + m_CurrentSpeed);
    }
}
```
