---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation.CrossFade.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation.CrossFade.html"
source_sha256: 3200fe7c986013c4cfaf6637a7997553d9bf5549ed07b0e9c1bc206faea4a347
---

# [Animation](Animation.md).CrossFade

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp
public void CrossFade(string animation,
float fadeLength = 0.3F,
PlayMode mode = PlayMode.StopSameLayer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animation | The name of the animation in the `Animation` component to crossfade to. |
| fadeLength | The duration of the crossfade in seconds. Negative values are clamped to 0 seconds. |
| mode | The layer behavior of the crossfade. This controls whether the crossfade is with animations on all layers or animations on the same later as `animation`. |

### Description

Fades in the animation with the name `animation` over a period of time defined by `fadeLength`.

If the mode is set to [PlayMode.StopSameLayer](PlayMode.StopSameLayer.md), animations on the same layer as `animation` are faded out while `animation` is faded in.
if the mode is set to [PlayMode.StopAll](PlayMode.StopAll.md), all animations are faded out while `animation` is faded in.  
  
If the animation is not set to be looping, it will be stopped and rewound after playing.  
  
The following example demonstrates how to switch between two animations using the CrossFade method.

```csharp
using UnityEngine;

[RequireComponent(typeof(Animation))]
public class AnimationCrossFadeExample : MonoBehaviour
{
    public bool IsRunning = false;
    Animation m_Animation;

    void Start()
    {
        m_Animation = GetComponent<Animation>();

        if (m_Animation.GetClip("walk") == null)
            Debug.LogError("Missing walk clip");

        if (m_Animation.GetClip("run") == null)
            Debug.LogError("Missing run clip");

        m_Animation.Play("walk");
    }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space))
        {
            IsRunning = !IsRunning;
            m_Animation.CrossFade(IsRunning ? "run" : "walk", .5f);
        }
    }
}
```

Additional resources: [Animation.Play](Animation.Play.md), [PlayMode](PlayMode.md).
