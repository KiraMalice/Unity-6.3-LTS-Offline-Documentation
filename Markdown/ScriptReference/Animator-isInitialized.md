---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator-isInitialized.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator-isInitialized.html"
source_sha256: 7889c297273d2045bd982e98cff88fa14136669063fbb82b4f29b2f0a942c1ed
---

# [Animator](Animator.md).isInitialized

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public bool isInitialized;
```

### Description

Returns whether the animator is initialized successfully.

See [Animator.Rebind](Animator.Rebind.md) to manually initialize the animator.

```csharp
using UnityEngine;

public class CheckAndRebind : MonoBehaviour
{
    Animator animator;

    void Start()
    {
        animator = GetComponent<Animator>();

        if (!animator.isInitialized)
            animator.Rebind();
    }
}
```
