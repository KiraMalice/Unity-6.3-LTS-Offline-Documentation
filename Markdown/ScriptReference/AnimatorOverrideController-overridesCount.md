---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorOverrideController-overridesCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorOverrideController-overridesCount.html"
source_sha256: 72aac39ab42bc0cb2971e2b7af7da214a91b815edabc583dbbce2ef7ab4605c1
---

# [AnimatorOverrideController](AnimatorOverrideController.md).overridesCount

## Declaration

```csharp
public int overridesCount;
```

### Description

Returns the count of overrides.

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
