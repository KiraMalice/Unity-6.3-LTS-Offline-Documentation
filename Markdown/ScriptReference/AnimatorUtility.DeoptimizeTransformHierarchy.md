---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorUtility.DeoptimizeTransformHierarchy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorUtility.DeoptimizeTransformHierarchy.html"
source_sha256: 370cc929b3ea61ec7cd6994ab6cc7e50c43e371f81e3b6e23ab49fe05edcefa7
---

# [AnimatorUtility](AnimatorUtility.md).DeoptimizeTransformHierarchy

## Declaration

```csharp
public static void DeoptimizeTransformHierarchy(GameObject go);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | GameObject to Deoptimize. |

### Description

This function will recreate all transform hierarchy under GameObject.

A call to this function at runtime will re-initialize the animator.  
  
Additional resources: [AnimatorUtility.OptimizeTransformHierarchy](AnimatorUtility.OptimizeTransformHierarchy.md), [Animator.hasTransformHierarchy](Animator-hasTransformHierarchy.md).
