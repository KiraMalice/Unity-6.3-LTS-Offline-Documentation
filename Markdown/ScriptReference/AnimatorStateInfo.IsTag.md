---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorStateInfo.IsTag.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorStateInfo.IsTag.html"
source_sha256: ea190f8aa0a94a63234b8b992e91194be6c4f6100040a1874b1ce388061d327c
---

# [AnimatorStateInfo](AnimatorStateInfo.md).IsTag

## Declaration

```csharp
public bool IsTag(string tag);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tag | The tag to check. |

### Returns

**bool**
True if the animation state has the specified tag, false otherwise.

### Description

Checks whether the animation state has the specified tag.

You can manually set a tag for each state in the [Animator State inspector](../Manual/class-State.md) or with the [AnimatorState.tag](Animations.AnimatorState-tag.md) property. Use [AnimatorStateInfo.IsTag](AnimatorStateInfo.IsTag.md) to query if an activate state in the [Animator](Animator.md) component has a tag that matches a specific string.
[AnimatorStateInfo.IsTag](AnimatorStateInfo.IsTag.md) calls [Animator.StringToHash](Animator.StringToHash.md) on the tag parameter and compares it to [AnimatorStateInfo.tagHash](AnimatorStateInfo-tagHash.md) internally; if you call that method often, consider precomputing the hash of the tag for a gain in performance.  
  
Additional resources: [AnimatorStateInfo.IsName](AnimatorStateInfo.IsName.md), [AnimatorState.tag](Animations.AnimatorState-tag.md).

```csharp
// This script demonstrates how to check if the current state of an Animator is tagged with a specific tag.

using UnityEngine;

[RequireComponent(typeof(Animator))]
public class AnimatorStateInfoIsTagExample : MonoBehaviour
{
    // The tag to check for.
    public string tagName = "Jump";

    // The Animator component on the GameObject this script is attached to.
    Animator m_Animator;

    void Start()
    {
        m_Animator = GetComponent<Animator>();
    }

    void Update()
    {
        // If the current state is tagged with the specified tag, log a message.
        var stateInfo = m_Animator.GetCurrentAnimatorStateInfo(0);
        if (stateInfo.IsTag(tagName))
        {
            Debug.Log($"Current state is tagged as {tagName}");
        }
    }
}
```
