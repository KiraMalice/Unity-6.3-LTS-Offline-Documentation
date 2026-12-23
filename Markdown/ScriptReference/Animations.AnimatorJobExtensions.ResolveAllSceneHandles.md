---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorJobExtensions.ResolveAllSceneHandles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorJobExtensions.ResolveAllSceneHandles.html"
source_sha256: 232d1473776a0e3121cf1900bf9e207d9bbdbb2ffd66284ab24b523f1ec31812
---

# [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md).ResolveAllSceneHandles

## Declaration

```csharp
public static void ResolveAllSceneHandles(Animator animator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The [Animator](Animator.md) instance that calls this method. |

### Description

Newly created handles are always resolved lazily on the next access when the jobs are run. To avoid a cpu spike while evaluating the jobs you can manually resolve all handles from the main thread.
