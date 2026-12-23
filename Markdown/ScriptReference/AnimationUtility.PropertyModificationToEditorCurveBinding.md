---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.PropertyModificationToEditorCurveBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.PropertyModificationToEditorCurveBinding.html"
source_sha256: 5dfa5c4990447de61762c6e04b236734514c3ff475569a10a9cad73b1eb43916
---

# [AnimationUtility](AnimationUtility.md).PropertyModificationToEditorCurveBinding

## Declaration

```csharp
public static Type PropertyModificationToEditorCurveBinding(PropertyModification modification,
GameObject gameObject,
out EditorCurveBinding binding);
```

### Parameters

| Parameter | Description |
| --- | --- |
| modification | The [PropertyModification](PropertyModification.md) to be converted. |
| gameObject | The root game object of the animated hierarchy. |
| binding | The resulting [EditorCurveBinding](EditorCurveBinding.md). |

### Returns

**Type**
The type of the animated value.

### Description

Use this method to convert a [PropertyModification](PropertyModification.md) to an [EditorCurveBinding](EditorCurveBinding.md).

The [AnimationWindow](AnimationWindow.md) uses this method when it filters property modifications from [Undo.postprocessModifications](Undo-postprocessModifications.md), during keyframe operations.
