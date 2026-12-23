---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetCurrentAnimatorClipInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetCurrentAnimatorClipInfo.html"
source_sha256: 0e7d3efc17a5f12d5e59c9ef0623e0f2d46c28c493a97a3c1d1c513e4e978d0e
---

# [Animator](Animator.md).GetCurrentAnimatorClipInfo

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public AnimatorClipInfo[] GetCurrentAnimatorClipInfo(int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerIndex | The layer index. |

### Returns

**AnimatorClipInfo[]**
An array of all the [AnimatorClipInfo](AnimatorClipInfo.md) in the current state.

### Description

Returns an array of all the [AnimatorClipInfo](AnimatorClipInfo.md) in the current state of the given layer.

```csharp
//This script outputs the name and length of the Animation clip played at start-up.

using UnityEngine;

public class GetCurrentAnimatorClipInfoExample : MonoBehaviour
{
    Animator m_Animator;
    string m_ClipName;
    AnimatorClipInfo[] m_CurrentClipInfo;

    float m_CurrentClipLength;

    void Start()
    {
        //Get them_Animator, which you attach to the GameObject you intend to animate.
        m_Animator = gameObject.GetComponent<Animator>();
        //Fetch the current Animation clip information for the base layer
        m_CurrentClipInfo = this.m_Animator.GetCurrentAnimatorClipInfo(0);
        //Access the current length of the clip
        m_CurrentClipLength = m_CurrentClipInfo[0].clip.length;
        //Access the Animation clip name
        m_ClipName = m_CurrentClipInfo[0].clip.name;
    }

    void OnGUI()
    {
        //Output the current Animation name and length to the screen
        GUI.Label(new Rect(0, 0, 200, 20),  "Clip Name : " + m_ClipName);
        GUI.Label(new Rect(0, 30, 200, 20),  "Clip Length : " + m_CurrentClipLength);
    }
}
```

---

## Declaration

```csharp
public void GetCurrentAnimatorClipInfo(int layerIndex,
List<AnimatorClipInfo> clips);
```

### Parameters

| Parameter | Description |
| --- | --- |
| layerIndex | The layer index. |
| clips | The list of [AnimatorClipInfo](AnimatorClipInfo.md) to fill. |

### Description

Fills `clips` with the list of all the [AnimatorClipInfo](AnimatorClipInfo.md) in the current state of the given layer.

Additional resources: [GetCurrentAnimatorClipInfoCount](Animator.GetCurrentAnimatorClipInfoCount.md).
