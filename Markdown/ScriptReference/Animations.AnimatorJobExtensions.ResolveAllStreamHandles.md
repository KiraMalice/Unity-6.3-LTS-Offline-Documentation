---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorJobExtensions.ResolveAllStreamHandles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorJobExtensions.ResolveAllStreamHandles.html"
source_sha256: 291df9cc510cc8e82fcbabb33429f4aa3563bc581280ca8dfb05e4b68b526fc8
---

# [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md).ResolveAllStreamHandles

## Declaration

```csharp
public static void ResolveAllStreamHandles(Animator animator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The [Animator](Animator.md) instance that calls this method. |

### Description

Newly created handles are always resolved lazily on the next access when the jobs are run. To avoid a cpu spike while evaluating the jobs you can manually resolve all handles from the main thread.
