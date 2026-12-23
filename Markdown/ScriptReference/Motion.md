---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Motion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Motion.html"
source_sha256: 715be2e8e9b232624a9b1e448324820cb078675fc03cc954283b6dd73e40b418
---

# Motion

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Stores a reference to an animation asset associated with a [State Machine](../Manual/AnimationStateMachines.md) state.

The [Motion](Motion.md) class acts as an abstraction for APIs that accept either the [AnimationClip](AnimationClip.md) or [BlendTree](Animations.BlendTree.md) animation classes.  
  
Additional resources: [AnimatorState.motion](Animations.AnimatorState-motion.md), [AnimatorController.AddMotion](Animations.AnimatorController.AddMotion.md), [BlendTree.AddChild](Animations.BlendTree.AddChild.md).  
  
This example demonstrates how to create a [BlendTree](Animations.BlendTree.md) from a selection of [AnimationClips](AnimationClip.md). This example also demonstrates how a [BlendTree](Animations.BlendTree.md) is composed of two or more child [Motion](Motion.md)s, and how to use a [BlendTree](Animations.BlendTree.md) to instantiate an [AnimatorState](Animations.AnimatorState.md).

```csharp
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.Animations;
using UnityEngine;

static class MotionClassExample
{
    [MenuItem("Example/Create Animator Controller From Selected Clips")]
    static void CreateAnimatorControllerFromClips()
    {
        // Get the Motion-derived assets in the selection. You can only do this with AnimationClip assets.
        var motions = new List<Motion>();
        foreach (var obj in Selection.objects)
        {
            if (obj is Motion clip)
            {
                motions.Add(clip);
            }
        }

        if (motions.Count == 0)
        {
            Debug.LogWarning("No clips selected");
            return;
        }

        // Create an AnimationController in the project.
        var animatorController =
            AnimatorController.CreateAnimatorControllerAtPath(
                AssetDatabase.GenerateUniqueAssetPath("Assets/MotionExample.controller"));

        // Create a BlendTree that blends between the selected Motion objects.
        var blendTree = new BlendTree { name = "Default" };
        for (var i = 0; i < motions.Count; i++)
        {
            var clip = motions[i];
            blendTree.AddChild(clip, (float)i / motions.Count);
        }

        // Create a new state from the BlendTree (which is itself a Motion).
        animatorController.AddMotion(blendTree);

        // Make sure the BlendTree is persisted.
        AssetDatabase.AddObjectToAsset(blendTree, animatorController);

        // Show the new  AnimatorController in the project window.
        Selection.activeObject = animatorController;
        EditorGUIUtility.PingObject(animatorController);
    }
}
```

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHashCode](Object.GetHashCode.md) | Returns the hash code for the object. |
| [GetInstanceID](Object.GetInstanceID.md) | Gets the instance ID of the object. |
| [ToString](Object.ToString.md) | Returns the name of the object. |

### Static Methods

| Method | Description |
| --- | --- |
| [Destroy](Object.Destroy.md) | Removes a GameObject, component, or asset. |
| [DestroyImmediate](Object.DestroyImmediate.md) | Destroys the specified object immediately. Use with caution and in Edit mode only. |
| [DontDestroyOnLoad](Object.DontDestroyOnLoad.md) | Do not destroy the target Object when loading a new Scene. |
| [FindAnyObjectByType](Object.FindAnyObjectByType.md) | Retrieves any active loaded object of Type T. |
| [FindFirstObjectByType](Object.FindFirstObjectByType.md) | Retrieves the first active loaded object of Type type. |
| [FindObjectsByType](Object.FindObjectsByType.md) | Retrieves a list of all loaded objects of Type type and sorts the results according to sortMode. |
| [Instantiate](Object.Instantiate.md) | Clones the object original and returns the clone. |
| [InstantiateAsync](Object.InstantiateAsync.md) | Captures a snapshot of the original object that's related to another GameObject and obtains an AsyncInstantiateOperation instance of the resulting objects. |

### Operators

| Operator | Description |
| --- | --- |
| [bool](Object-operator_Object.md) | Determines whether the object exists. |
| [operator !=](Object-operator_ne.md) | Compares if two objects refer to a different object. |
| [operator ==](Object-operator_eq.md) | Compares two object references to see if they refer to the same object. |
