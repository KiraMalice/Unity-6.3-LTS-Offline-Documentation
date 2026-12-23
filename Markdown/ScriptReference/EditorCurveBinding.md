---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorCurveBinding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorCurveBinding.html"
source_sha256: 2bbe0188cf87c76558957c4aab954fdf4eb2b50b3b8c52295bebc9b8cc5ecd7c
---

# EditorCurveBinding

struct in
UnityEditor

## Declaration

```csharp

```

### Description

Identifies an animatable property on a [Component](Component.md) or [GameObject](GameObject.md).

The [AnimationWindow](AnimationWindow.md) uses editor curve binding to identify animation properties. This makes clip authoring possible.  
  
You can use this binding to get, set or replace a curve in an [AnimationClip](AnimationClip.md) when clip authoring. To do this, use the [AnimationUtility.GetCurveBindings](AnimationUtility.GetCurveBindings.md) and [AnimationUtility.GetObjectReferenceCurveBindings](AnimationUtility.GetObjectReferenceCurveBindings.md) methods to retrieve the array of the animated bindings for an [AnimationClip](AnimationClip.md). For a single property, use [AnimationUtility.GetEditorCurve](AnimationUtility.GetEditorCurve.md) or [AnimationUtility.GetObjectReferenceCurve](AnimationUtility.GetObjectReferenceCurve.md) to retrieve the curve identified by the editor curve binding of an [AnimationClip](AnimationClip.md). Use the [AnimationUtility.SetEditorCurve](AnimationUtility.SetEditorCurve.md) or [AnimationUtility.SetObjectReferenceCurve](AnimationUtility.SetObjectReferenceCurve.md) to set the curve.
When recording live animation with the [GameObjectRecorder](Animations.GameObjectRecorder.md), use the [GameObjectRecorder.Bind](Animations.GameObjectRecorder.Bind.md) method to bind a GameObject property identified by an editor curve binding.  
  
Additional resources: [AnimationUtility](AnimationUtility.md) [GameObjectRecorder](Animations.GameObjectRecorder.md).

```csharp
using UnityEditor;
using UnityEngine;

public static class EditorCurveBindingExample
{
    // Change these values to match the prefix you want to remove and add.
    // For example, properties with paths "", "Hips", "Hips/LeftLeg",
    // are moved to "Root", "Root/Hips", "Root/Hips/LeftLeg".
    private const string k_PrefixToRemove = "";
    private const string k_PrefixToAdd = "Root";

    // This example moves the animated properties parented to `prefixToRemove` to
    // new properties parented to `prefixToAdd` on a selected animation clip.
    [MenuItem("Example/Reparent Animated Properties On Selected Animation Clip")]
    static void ReparentAnimatedPropertiesOnSelectedAnimationClip()
    {
        var clip = Selection.activeObject as AnimationClip;
        if (clip == null)
        {
            Debug.LogError("No animation clip selected.");
            return;
        }

        var clipBindings = AnimationUtility.GetCurveBindings(clip);

        foreach (var binding in clipBindings)
        {
            if (binding.path.StartsWith(k_PrefixToRemove))
            {
                var newBinding = binding;
                newBinding.path = binding.path.Substring(k_PrefixToRemove.Length);
                if (newBinding.path.StartsWith('/'))
                    newBinding.path = newBinding.path.Substring(1);

                if (string.IsNullOrEmpty(newBinding.path))
                    newBinding.path = k_PrefixToAdd;
                else if (!string.IsNullOrEmpty(k_PrefixToAdd))
                    newBinding.path = k_PrefixToAdd + "/" + newBinding.path;

                var curve = AnimationUtility.GetEditorCurve(clip, binding);

                // You rename curves by removing the old curve and adding a new one
                // with a new binding. You can also use the
                // AnimationUtility.SetEditorCurves method to set multiple curves at once.
                AnimationUtility.SetEditorCurve(clip, binding, null);
                AnimationUtility.SetEditorCurve(clip, newBinding, curve);
            }
        }

        AssetDatabase.SaveAssetIfDirty(clip);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [isDiscreteCurve](EditorCurveBinding-isDiscreteCurve.md) | Returns true if the binding is a discrete curve. Returns false otherwise. (Read Only) |
| [isPPtrCurve](EditorCurveBinding-isPPtrCurve.md) | Returns true if the binding is an object curve. Returns false otherwise (Read Only) |
| [isSerializeReferenceCurve](EditorCurveBinding-isSerializeReferenceCurve.md) | Returns true if the binding is to a curve that points to field on a SerializeReference instance. Returns false otherwise. (Read Only) |
| [path](EditorCurveBinding-path.md) | The transform path of the object that is animated. |
| [propertyName](EditorCurveBinding-propertyName.md) | The name of the property to be animated. |
| [type](EditorCurveBinding-type.md) | The type of the property to be animated. |

### Static Methods

| Method | Description |
| --- | --- |
| [DiscreteCurve](EditorCurveBinding.DiscreteCurve.md) | Creates a preconfigured binding for a curve where values should not be interpolated. |
| [FloatCurve](EditorCurveBinding.FloatCurve.md) | Creates a preconfigured binding for a float curve. |
| [PPtrCurve](EditorCurveBinding.PPtrCurve.md) | Creates a preconfigured binding for a curve that points to an Object. |
| [SerializeReferenceCurve](EditorCurveBinding.SerializeReferenceCurve.md) | Creates a preconfigured binding for a curve that points to a SerializeReference instance field. |
