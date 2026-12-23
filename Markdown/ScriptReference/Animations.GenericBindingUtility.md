---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GenericBindingUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GenericBindingUtility.html"
source_sha256: 13df076b8b44b11ffbac867e959e0f05d2be071d49ace8578de229780ee600ab
---

# GenericBindingUtility

class in
UnityEngine.Animations

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Animation utility functions for reading and writing values from Unity components.

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Animations;
using UnityEditor;
using Unity.Collections;
using System.Linq;

public class AnimationClipPlayer : MonoBehaviour
{
    public AnimationClip        animationClip;
    public float                time;

    List<AnimationCurve>        curves;

    NativeArray<BoundProperty>  floatProperties;
    NativeArray<BoundProperty>  intProperties;
    NativeArray<float>          floatValues;
    NativeArray<int>            intValues;

    void Start()
    {
        var editorCurveBindings = AnimationUtility.GetCurveBindings(animationClip);
        editorCurveBindings = editorCurveBindings.Where(editorCurveBinding =>
            editorCurveBinding.type != typeof(Transform) && !editorCurveBinding.isPPtrCurve && !editorCurveBinding.isDiscreteCurve
            ).ToArray();

        curves = new List<AnimationCurve>(editorCurveBindings.Length);
        for (var i = 0; i < editorCurveBindings.Length; i++)
        {
            curves.Add(AnimationUtility.GetEditorCurve(animationClip, editorCurveBindings[i]));
        }

        var genericBindings = new NativeArray<GenericBinding>(AnimationUtility.EditorCurveBindingsToGenericBindings(editorCurveBindings), Allocator.Temp);
        GenericBindingUtility.BindProperties(gameObject, genericBindings, out floatProperties, out intProperties, Allocator.Persistent);

        floatValues = new NativeArray<float>(floatProperties.Length, Allocator.Persistent);
        intValues = new NativeArray<int>(intProperties.Length, Allocator.Persistent);
    }

    private void OnDestroy()
    {
        floatProperties.Dispose();
        floatValues.Dispose();
        intProperties.Dispose();
        intValues.Dispose();
    }

    // Update is called once per frame
    void Update()
    {
        for (int i = 0; i < curves.Count; i++)
        {
            floatValues[i] = curves[i].Evaluate(time);
        }

        GenericBindingUtility.SetValues(floatProperties, floatValues);
    }
}
```

### Static Methods

| Method | Description |
| --- | --- |
| [BindProperties](Animations.GenericBindingUtility.BindProperties.md) | Retrieves the list of BoundProperty defined by the list of GenericBinding. |
| [CreateGenericBinding](Animations.GenericBindingUtility.CreateGenericBinding.md) | Retrieves the GenericBinding that represents a specific property associated with a GameObject or one of its components. |
| [GetAnimatableBindings](Animations.GenericBindingUtility.GetAnimatableBindings.md) | Retrieves the animatable bindings for a specific GameObject. |
| [GetCurveBindings](Animations.GenericBindingUtility.GetCurveBindings.md) | Retrieves the curve bindings from an animation clip. |
| [GetValues](Animations.GenericBindingUtility.GetValues.md) | Retrieves the float or integer value for each [[BoundProperty]. |
| [SetValues](Animations.GenericBindingUtility.SetValues.md) | Sets the float or integer value for each [[BoundProperty]. |
| [UnbindProperties](Animations.GenericBindingUtility.UnbindProperties.md) | Unbinds and frees all resources used by a list of BoundProperty. |
