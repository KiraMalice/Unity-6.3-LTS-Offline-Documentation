---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.html"
source_sha256: 6abd37c18e3713a0ad8504057647fd9b47b8927f4a95d0bfc3efc3dd1a06121f
---

# AnimationUtility

class in
UnityEditor

## Declaration

```csharp

```

### Description

Editor utility functions for modifying animation clips.

### Static Properties

| Property | Description |
| --- | --- |
| [onCurveWasModified](AnimationUtility-onCurveWasModified.md) | Called when an animation curve, in an animation clip, is modified. |

### Static Methods

| Method | Description |
| --- | --- |
| [CalculateTransformPath](AnimationUtility.CalculateTransformPath.md) | Retrieves the path from the root Transform to the target Transform. |
| [EditorCurveBindingsToGenericBindings](AnimationUtility.EditorCurveBindingsToGenericBindings.md) | Converts EditorCurveBinding to GenericBinding. |
| [GetAnimatableBindings](AnimationUtility.GetAnimatableBindings.md) | Retrieves the animatable bindings for a specific GameObject. |
| [GetAnimatedObject](AnimationUtility.GetAnimatedObject.md) | Retrieves the animated object that the binding points to. |
| [GetAnimationClips](AnimationUtility.GetAnimationClips.md) | Retrieves an array of animation clips associated with a GameObject or component. GetAnimationClips(Animation) is obsolete and has been replaced with GetAnimationClips(GameObject). |
| [GetAnimationEvents](AnimationUtility.GetAnimationEvents.md) | Retrieves all animation events associated with an animation clip. |
| [GetCurveBindings](AnimationUtility.GetCurveBindings.md) | Retrieves the float curve bindings in an animation clip. |
| [GetDiscreteIntValue](AnimationUtility.GetDiscreteIntValue.md) | Retrieves the discrete integer value that the binding points to. |
| [GetEditorCurve](AnimationUtility.GetEditorCurve.md) | Retrieves the float curve that the binding points to. |
| [GetFloatValue](AnimationUtility.GetFloatValue.md) | Retrieves the float value that the binding points to. |
| [GetKeyBroken](AnimationUtility.GetKeyBroken.md) | Retrieves the broken tangent flag for a specfic keyframe. |
| [GetKeyLeftTangentMode](AnimationUtility.GetKeyLeftTangentMode.md) | Retrieves the left tangent mode of the keyframe at a specific index. |
| [GetKeyRightTangentMode](AnimationUtility.GetKeyRightTangentMode.md) | Retrieves the right tangent mode of the keyframe at a specific index. |
| [GetObjectReferenceCurve](AnimationUtility.GetObjectReferenceCurve.md) | Retrieves the object reference curve that the binding points to. |
| [GetObjectReferenceCurveBindings](AnimationUtility.GetObjectReferenceCurveBindings.md) | Retrieves the object reference curve bindings stored in the animation clip. |
| [GetObjectReferenceValue](AnimationUtility.GetObjectReferenceValue.md) | Retrieves the object value that the binding points to. |
| [PropertyModificationToEditorCurveBinding](AnimationUtility.PropertyModificationToEditorCurveBinding.md) | Use this method to convert a PropertyModification to an EditorCurveBinding. |
| [SetAdditiveReferencePose](AnimationUtility.SetAdditiveReferencePose.md) | Sets the additive reference pose from referenceClip at time for animation clip clip. |
| [SetAnimationClips](AnimationUtility.SetAnimationClips.md) | Sets the array of animation clips to be referenced in the Animation component. |
| [SetAnimationEvents](AnimationUtility.SetAnimationEvents.md) | Replaces all animation events in the animation clip. |
| [SetEditorCurve](AnimationUtility.SetEditorCurve.md) | Adds, modifies, or removes an editor float curve in an animation clip. |
| [SetEditorCurves](AnimationUtility.SetEditorCurves.md) | Adds, modifies, or removes multiple editor float curves in an animation clip. |
| [SetKeyBroken](AnimationUtility.SetKeyBroken.md) | Change the specified keyframe broken tangent flag. |
| [SetKeyLeftTangentMode](AnimationUtility.SetKeyLeftTangentMode.md) | Change the specified keyframe tangent mode. |
| [SetKeyRightTangentMode](AnimationUtility.SetKeyRightTangentMode.md) | Change the specified keyframe tangent mode. |
| [SetObjectReferenceCurve](AnimationUtility.SetObjectReferenceCurve.md) | Adds, modifies, or removes an object reference curve in an animation clip. |
| [SetObjectReferenceCurves](AnimationUtility.SetObjectReferenceCurves.md) | Adds, modifies, or removes object references curve in an animation clip. |

### Delegates

| Delegate | Description |
| --- | --- |
| [OnCurveWasModified](AnimationUtility.OnCurveWasModified.md) | Triggered when an animation curve, in an animation clip, has been modified. |
