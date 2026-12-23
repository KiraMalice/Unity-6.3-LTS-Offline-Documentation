---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorOverrideController-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorOverrideController-ctor.html"
source_sha256: 3b1cd965913968f76515d85a5c7737ee1b2a33f5bd436aa61a3b4412a3c05445
---

# AnimatorOverrideController Constructor

## Declaration

```csharp
public AnimatorOverrideController();
```

### Description

Creates an empty Animator Override Controller.

---

## Declaration

```csharp
public AnimatorOverrideController(RuntimeAnimatorController controller);
```

### Parameters

| Parameter | Description |
| --- | --- |
| controller | Runtime Animator Controller to override. |

### Description

Creates an Animator Override Controller that overrides **controller**.

Although the Animator Override Controller doesn't support nested Animator Override Controller, this constructor will find the right controller for you.

```csharp
using UnityEngine;

public class SwapWeapon : MonoBehaviour
{
    protected Animator animator;
    protected AnimatorOverrideController animatorOverrideController;

    public void Start()
    {
        animator = GetComponent<Animator>();

        animatorOverrideController = new AnimatorOverrideController(animator.runtimeAnimatorController);
        animator.runtimeAnimatorController = animatorOverrideController;
    }
}
```
