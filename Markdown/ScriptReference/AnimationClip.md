---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationClip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationClip.html"
source_sha256: 1c4ee9bb3ffb6e5bb40d974b5b34c8f90a68bed94a3c4bad27024a134b69fb50
---

# AnimationClip

class in
UnityEngine

/

Inherits from:[Motion](Motion.md)

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

[Switch to Manual](../Manual/class-AnimationClip.md "Go to AnimationClip Component in the Manual")

## Declaration

```csharp

```

### Description

Provides an asset that assigns animation curves to animatable properties.

The [Animation](Animation.md) component and the [Animator](Animator.md) component use the [AnimationClip](AnimationClip.md) asset to animate [GameObject](GameObject.md) and [Component](Component.md) properties.  
  
**Supported Animatable Types**  
  
When you create an [AnimationClip](AnimationClip.md) asset with an [Animation](Animation.md) component, you must set `legacy` to true. Use the [Animation](Animation.md) component to animate the following public or serialized properties for a [GameObject](GameObject.md) or [Component](Component.md):

- float values
- boolean values (casted to float)
- integer values (casted to float)
- discrete integer values (using the attribute [DiscreteEvaluationAttribute](Animations.DiscreteEvaluationAttribute.md) and reinterpreted to float)

For `legacy` clips, use the SetCurve method to assign new curves in the Editor and at runtime.  
  
When you create an [AnimationClip](AnimationClip.md) asset for an [Animator](Animator.md) component, you can animate the following public or serialized properties:

- float values
- boolean values (cast as float)
- integer values (cast as float)
- discrete integer values (use the [DiscreteEvaluationAttribute](Animations.DiscreteEvaluationAttribute.md) attribute reinterpreted as a float)
- Object reference values (saved as an [ObjectReferenceKeyframe](ObjectReferenceKeyframe.md))

**Curve creation**
  
  
In the Editor, it is recommended that you use the [AnimationUtility.SetEditorCurve](AnimationUtility.SetEditorCurve.md) and [AnimationUtility.SetEditorCurves](AnimationUtility.SetEditorCurves.md) methods to assign one or many [AnimationCurve](AnimationCurve.md) objects for each float property and each boolean, integer, or discrete integer reinterpreted as a float.  
  
In the Editor and at runtime, you can use the SetCurve method to assign an [AnimationCurve](AnimationCurve.md) to an animation clip.
You can also modify an animation clip at runtime but this modification is only recognized by the [Animation](Animation.md) component. The [Animator](Animator.md) component requires that clips are compiled to an optimized representation and this compilation process is not available at runtime.   
  
Use the [AnimationUtility.SetObjectReferenceCurve](AnimationUtility.SetObjectReferenceCurve.md) and [AnimationUtility.SetObjectReferenceCurves](AnimationUtility.SetObjectReferenceCurves.md) methods to create and assign new [ObjectReferenceKeyframe](ObjectReferenceKeyframe.md) arrays of Object reference properties. **Note:** This is only supported by the [Animator](Animator.md) component.  
  
**Curve query**  
  
Use the [AnimationUtility.GetEditorCurve](AnimationUtility.GetEditorCurve.md) method to retrieve an [AnimationCurve](AnimationCurve.md) for a float property.  
  
Use the [AnimationUtility.GetObjectReferenceCurve](AnimationUtility.GetObjectReferenceCurve.md) method to retrieve an [ObjectReferenceKeyframe](ObjectReferenceKeyframe.md) array for an
Object reference property. **Note:** This is only supported by the [Animator](Animator.md) component.  
  
**Animation Events management**  
  
In the editor, use the [AnimationUtility.SetAnimationEvents](AnimationUtility.SetAnimationEvents.md) method to set or replace the [AnimationEvent](AnimationEvent.md) array for the [AnimationClip](AnimationClip.md).
Use the [AnimationUtility.GetAnimationEvents](AnimationUtility.GetAnimationEvents.md) method to retrieve the [AnimationEvent](AnimationEvent.md) array from the [AnimationClip](AnimationClip.md).  
  
Additional resources: [Animation](Animation.md) [Animator](Animator.md) [AnimationCurve](AnimationCurve.md) [ObjectReferenceKeyframe](ObjectReferenceKeyframe.md) [AnimationEvent](AnimationEvent.md)

```csharp
// Create a new MonoBehaviour in your project and paste in the following code.

using UnityEngine;

// The example creates a new MonoBehaviour that is used alongside a Camera component.
// At runtime, the component will create a procedural clip to animate the Camera field of view
// property and automatically play that clip on an Animation component.
[RequireComponent(typeof(Camera))]
public class ProceduralFieldOfViewAnimation : MonoBehaviour
{
    void OnEnable()
    {
        AnimationClip clip = new AnimationClip();
        AnimationCurve curve = AnimationCurve.Linear(0.0f, 60.0f, 10.0f, 90.0f);
        clip.SetCurve("", typeof(Camera), "field of view", curve);
        clip.legacy = true;

        if (!TryGetComponent<Animation>(out var animation))
            animation = gameObject.AddComponent<Animation>();

        animation.AddClip(clip, "animfov");
        animation.Play("animfov");
    }
}
```

```csharp
using UnityEditor;
using UnityEngine;

static class AnimationClipWithAnimationCurvesExample
{
    // This example creates an AnimationClip with a single frame that captures the pose of a GameObject hierarchy.
    // The clip is saved as an asset in the project.
    [MenuItem("Example/Create Animation Clip Pose From GameObject")]
    static void CreateAnimationClipPoseFromGameObject()
    {
        var selectedGameObject = Selection.activeGameObject;
        if (selectedGameObject == null)
        {
            Debug.LogError("Please select a GameObject to create a clip for.");
            return;
        }

        AnimationClip clip = new AnimationClip();

        var transforms = selectedGameObject.GetComponentsInChildren<Transform>();
        var numberOfCurves = transforms.Length * 10; // 3 for position, 4 for rotation, 3 for scale

        var bindings = new EditorCurveBinding[numberOfCurves];
        var curves = new AnimationCurve[numberOfCurves];

        for (int i = 0; i < transforms.Length; ++i)
        {
            var startIndex = i * 10;

            var transform = transforms[i];
            var path = AnimationUtility.CalculateTransformPath(transform, selectedGameObject.transform);

            var index = startIndex;
            bindings[index++] = EditorCurveBinding.FloatCurve(path, typeof(Transform), "m_LocalPosition.x");
            bindings[index++] = EditorCurveBinding.FloatCurve(path, typeof(Transform), "m_LocalPosition.y");
            bindings[index++] = EditorCurveBinding.FloatCurve(path, typeof(Transform), "m_LocalPosition.z");

            bindings[index++] = EditorCurveBinding.FloatCurve(path, typeof(Transform), "m_LocalRotation.x");
            bindings[index++] = EditorCurveBinding.FloatCurve(path, typeof(Transform), "m_LocalRotation.y");
            bindings[index++] = EditorCurveBinding.FloatCurve(path, typeof(Transform), "m_LocalRotation.z");
            bindings[index++] = EditorCurveBinding.FloatCurve(path, typeof(Transform), "m_LocalRotation.w");

            bindings[index++] = EditorCurveBinding.FloatCurve(path, typeof(Transform), "m_LocalScale.x");
            bindings[index++] = EditorCurveBinding.FloatCurve(path, typeof(Transform), "m_LocalScale.y");
            bindings[index] = EditorCurveBinding.FloatCurve(path, typeof(Transform), "m_LocalScale.z");

            transform.GetLocalPositionAndRotation(out var localPosition, out var localRotation);
            var localScale = transform.localScale;

            index = startIndex;
            curves[index++] = AnimationCurve.Constant(0f, 1f, localPosition.x);
            curves[index++] = AnimationCurve.Constant(0f, 1f, localPosition.y);
            curves[index++] = AnimationCurve.Constant(0f, 1f, localPosition.z);

            curves[index++] = AnimationCurve.Constant(0f, 1f, localRotation.x);
            curves[index++] = AnimationCurve.Constant(0f, 1f, localRotation.y);
            curves[index++] = AnimationCurve.Constant(0f, 1f, localRotation.z);
            curves[index++] = AnimationCurve.Constant(0f, 1f, localRotation.w);

            curves[index++] = AnimationCurve.Constant(0f, 1f, localScale.x);
            curves[index++] = AnimationCurve.Constant(0f, 1f, localScale.y);
            curves[index] = AnimationCurve.Constant(0f, 1f, localScale.z);
        }

        AnimationUtility.SetEditorCurves(clip, bindings, curves);

        AssetDatabase.CreateAsset(clip, AssetDatabase.GenerateUniqueAssetPath($"Assets/{selectedGameObject.name}-Pose.anim"));
    }
}
```

```csharp
using UnityEditor;
using UnityEngine;

static class AnimationClipWithObjectReferenceKeyframesExample
{
    // This example creates an AnimationClip of a sequence of sprites selected
    // in the project view. The clip is saved as an asset in the project.
    [MenuItem("Example/Create Flip Book Animation Clip From Sprites")]
    static void CreateFlipBookAnimationClipFromSprites()
    {
        var selectedSprites = Selection.GetFiltered<Sprite>(SelectionMode.Unfiltered);
        if (selectedSprites == null || selectedSprites.Length == 0)
        {
            Debug.LogError("Please select sprites in the project view to create a clip for.");
            return;
        }

        AnimationClip clip = new AnimationClip();

        var spriteCurve = new ObjectReferenceKeyframe[selectedSprites.Length];
        for (int i = 0; i < selectedSprites.Length; ++i)
        {
            var sprite = selectedSprites[i];
            spriteCurve[i] = new ObjectReferenceKeyframe
            {
                time = i/clip.frameRate,
                value = sprite
            };
        }

        var spriteBinding = EditorCurveBinding.PPtrCurve("", typeof(SpriteRenderer), "m_Sprite");
        AnimationUtility.SetObjectReferenceCurve(clip, spriteBinding, spriteCurve);

        AssetDatabase.CreateAsset(clip, AssetDatabase.GenerateUniqueAssetPath($"Assets/FlipBookClip.anim"));
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [empty](AnimationClip-empty.md) | Returns true if the animation clip has no curves and no events. |
| [events](AnimationClip-events.md) | Animation Events for this animation clip. |
| [frameRate](AnimationClip-frameRate.md) | Frame rate at which keyframes are sampled. (Read Only) |
| [hasGenericRootTransform](AnimationClip-hasGenericRootTransform.md) | Returns true if the Animation has animation on the root transform. |
| [hasMotionCurves](AnimationClip-hasMotionCurves.md) | Returns true if the AnimationClip has root motion curves. |
| [hasMotionFloatCurves](AnimationClip-hasMotionFloatCurves.md) | Returns true if the AnimationClip has editor curves for its root motion. |
| [hasRootCurves](AnimationClip-hasRootCurves.md) | Returns true if the AnimationClip has root Curves. |
| [humanMotion](AnimationClip-humanMotion.md) | Returns true if the animation contains curve that drives a humanoid rig. |
| [legacy](AnimationClip-legacy.md) | Set to true if the AnimationClip will be used with the Legacy Animation component ( instead of the Animator ). |
| [length](AnimationClip-length.md) | Animation length in seconds. (Read Only) |
| [localBounds](AnimationClip-localBounds.md) | AABB of this Animation Clip in local space of Animation component that it is attached too. |
| [wrapMode](AnimationClip-wrapMode.md) | Sets the default wrap mode used in the animation state. |

### Constructors

| Constructor | Description |
| --- | --- |
| [AnimationClip](AnimationClip-ctor.md) | Creates a new animation clip. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddEvent](AnimationClip.AddEvent.md) | Adds an animation event to the clip. |
| [ClearCurves](AnimationClip.ClearCurves.md) | Clears all curves from the clip. |
| [EnsureQuaternionContinuity](AnimationClip.EnsureQuaternionContinuity.md) | Realigns quaternion keys to ensure shortest interpolation paths. |
| [SampleAnimation](AnimationClip.SampleAnimation.md) | Samples an animation at a given time for any animated properties. |
| [SetCurve](AnimationClip.SetCurve.md) | Assigns the curve to animate a specific property. |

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
