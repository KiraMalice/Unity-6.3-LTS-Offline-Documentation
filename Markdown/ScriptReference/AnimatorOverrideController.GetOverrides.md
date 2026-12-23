---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorOverrideController.GetOverrides.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorOverrideController.GetOverrides.html"
source_sha256: 9fa2472083594a84727031fbf8ef3ad4825772f953abdb0801e5b4c2711d5b89
---

# [AnimatorOverrideController](AnimatorOverrideController.md).GetOverrides

## Declaration

```csharp
public void GetOverrides(List<KeyValuePair<AnimationClip,AnimationClip>> overrides);
```

### Parameters

| Parameter | Description |
| --- | --- |
| overrides | Array to receive results. |

### Description

Gets the list of Animation Clip overrides currently defined in this Animator Override Controller.

This function is allocation-free if you pre-allocate the overrides list with [AnimatorOverrideController.overridesCount](AnimatorOverrideController-overridesCount.md).

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class ResetOverrides : MonoBehaviour
{
    public AnimatorOverrideController overrideController;
    protected List<KeyValuePair<AnimationClip, AnimationClip>> overrides;

    public void ResetAllOverrides()
    {
        overrides = new List<KeyValuePair<AnimationClip, AnimationClip>>(overrideController.overridesCount);
        overrideController.GetOverrides(overrides);
        for (int i = 0; i < overrides.Count; ++i)
            overrides[i] = new KeyValuePair<AnimationClip, AnimationClip>(overrides[i].Key, null);
        overrideController.ApplyOverrides(overrides);
    }
}
```
