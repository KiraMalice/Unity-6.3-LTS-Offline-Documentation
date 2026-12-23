---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorJobExtensions.OpenAnimationStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorJobExtensions.OpenAnimationStream.html"
source_sha256: 1f4e4d230a4df83cb2e7b8f935209e95f5808091cdc6ed17ec13a43f255eca6f
---

# [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md).OpenAnimationStream

## Declaration

```csharp
public static bool OpenAnimationStream(Animator animator,
ref Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The [Animator](Animator.md) instance that calls this method. |
| stream | The new stream. |

### Returns

**bool**
Returns whether or not the stream has been opened.

### Description

Open a new stream on the [Animator](Animator.md).

The stream opened this way must be closed using [CloseAnimationStream](Animations.AnimatorJobExtensions.CloseAnimationStream.md).
