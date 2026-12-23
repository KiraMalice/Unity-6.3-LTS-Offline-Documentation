---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation.Rewind.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation.Rewind.html"
source_sha256: 2bcb2d0ac06668940c0bd2931e528683de732d462dfa3d31ba2e379991058ff9
---

# [Animation](Animation.md).Rewind

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp
public void Rewind(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the animation to rewind. |

### Description

Rewinds the animation named `name`.

Sets the time of the animation named `name` to 0. If there is no animation named `name`, nothing happens.

```csharp
using UnityEngine;

[RequireComponent(typeof(Animation))]
public class AnimationRewindExample : MonoBehaviour
{
    public AnimationClip walkClip;

    Animation m_Animation;

    void Start()
    {
        m_Animation = GetComponent<Animation>();

        if (walkClip != null)
        {
            m_Animation.AddClip(walkClip, "Walk");
            m_Animation.Play("Walk");
        }
    }

    private void Update()
    {
        if (m_Animation.IsPlaying("Walk"))
        {
            // This printed value increases with each Update because the clip is playing.
            Debug.Log($"Walk state time: {m_Animation["Walk"].time}.");

            if (Input.GetKeyDown(KeyCode.R))
            {
                m_Animation.Rewind("Walk");
                // The new state time will be 0.
                Debug.Log($"Walk state time: {m_Animation["Walk"].time}.");
            }
        }
    }
}
```

Additional resources: [AnimationState.time](AnimationState-time.md).

---

## Declaration

```csharp
public void Rewind();
```

### Description

Rewinds all animations.

Sets the time of all animations to 0.
Additional resources: [AnimationState.time](AnimationState-time.md).
