---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation.html"
source_sha256: 7b2e4704b2b44ffcc779416ea00b3a1f4869a16382b3f14621d774df984c3d41
---

# Animation

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp

```

### Description

The animation component is used to play back animations.

You can assign animation clips to the animation component and control playback from your script.
The animation system in Unity is weight-based and supports Animation Blending, Additive animations, Animation Mixing, Layers and full control over all aspects of playback.  
  
For an overview of animation scripting in Unity please [read this introduction](../Manual/AnimationOverview.md).  
  
[AnimationState](AnimationState.md) can be used to change the layer of an animation, modify playback speed, and for direct control over blending and mixing.  
  
Also [Animation](Animation.md) supports enumerators. Looping through all AnimationStates is performed like this:

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Animation anim;

    void Start()
    {
        anim = GetComponent<Animation>();
        foreach (AnimationState state in anim)
        {
            state.speed = 0.5F;
        }
    }
}
```

Additional resources: An overview of animation scripting in Unity is [here](../Manual/AnimationOverview.md).

### Properties

| Property | Description |
| --- | --- |
| [animatePhysics](Animation-animatePhysics.md) | When enabled, the physics system uses animated transforms from GameObjects with kinematic Rigidbody components to influence other GameObjects. |
| [clip](Animation-clip.md) | The default animation. |
| [cullingType](Animation-cullingType.md) | Controls culling of this Animation component. |
| [isPlaying](Animation-isPlaying.md) | Is an animation currently being played? |
| [localBounds](Animation-localBounds.md) | AABB of this Animation animation component in local space. |
| [playAutomatically](Animation-playAutomatically.md) | Should the default animation clip (the Animation.clip property) automatically start playing on startup? |
| [this[string]](Animation.Index_operator.md) | Returns the animation state named name. |
| [updateMode](Animation-updateMode.md) | Specifies the update mode of the Animation. |
| [wrapMode](Animation-wrapMode.md) | How should time beyond the playback range of the clip be treated? |

### Public Methods

| Method | Description |
| --- | --- |
| [AddClip](Animation.AddClip.md) | Adds a clip to the animation with name newName. |
| [Blend](Animation.Blend.md) | Blends the animation named animation towards targetWeight over the next time seconds. |
| [CrossFade](Animation.CrossFade.md) | Fades in the animation with the name animation over a period of time defined by fadeLength. |
| [CrossFadeQueued](Animation.CrossFadeQueued.md) | Cross fades an animation after previous animations has finished playing. |
| [GetClipCount](Animation.GetClipCount.md) | Get the number of clips currently assigned to this animation. |
| [IsPlaying](Animation.IsPlaying.md) | Is the animation named name playing? |
| [Play](Animation.Play.md) | Plays an animation without blending. |
| [PlayQueued](Animation.PlayQueued.md) | Plays an animation after previous animations has finished playing. |
| [RemoveClip](Animation.RemoveClip.md) | Remove clip from the animation list. |
| [Rewind](Animation.Rewind.md) | Rewinds the animation named name. |
| [Sample](Animation.Sample.md) | Samples animations at the current state. |
| [Stop](Animation.Stop.md) | Stops all playing animations that were started with this Animation. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [enabled](Behaviour-enabled.md) | True if this Behaviour is enabled, otherwise false. |
| [isActiveAndEnabled](Behaviour-isActiveAndEnabled.md) | Checks whether a component is enabled, attached to a GameObject that is active in the hierarchy, and the component's OnEnable has been called. |
| [gameObject](Component-gameObject.md) | The game object this component is attached to. A component is always attached to a game object. |
| [tag](Component-tag.md) | The tag of this game object. |
| [transform](Component-transform.md) | The Transform attached to this GameObject. |
| [transformHandle](Component-transformHandle.md) | The TransformHandle of this GameObject. |
| [hideFlags](Object-hideFlags.md) | Controls whether the object is hidden, saved with the scene, and editable by the user. |
| [name](Object-name.md) | The name of the object. |

### Public Methods

| Method | Description |
| --- | --- |
| [BroadcastMessage](Component.BroadcastMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object or any of its children. |
| [CompareTag](Component.CompareTag.md) | Checks the GameObject's tag against the defined tag. |
| [GetComponent](Component.GetComponent.md) | Gets a reference to a component of type T on the same GameObject as the component specified. |
| [GetComponentInChildren](Component.GetComponentInChildren.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any child of the GameObject. |
| [GetComponentIndex](Component.GetComponentIndex.md) | Gets the index of the component on its parent GameObject. |
| [GetComponentInParent](Component.GetComponentInParent.md) | Gets a reference to a component of type T on the same GameObject as the component specified, or any parent of the GameObject. |
| [GetComponents](Component.GetComponents.md) | Gets references to all components of type T on the same GameObject as the component specified. |
| [GetComponentsInChildren](Component.GetComponentsInChildren.md) | Gets references to all components of type T on the same GameObject as the component specified, and any child of the GameObject. |
| [GetComponentsInParent](Component.GetComponentsInParent.md) | Gets references to all components of type T on the same GameObject as the component specified, and any parent of the GameObject. |
| [SendMessage](Component.SendMessage.md) | Calls the method named methodName on every MonoBehaviour in this game object. |
| [SendMessageUpwards](Component.SendMessageUpwards.md) | Calls the method named methodName on every MonoBehaviour in this game object and on every ancestor of the behaviour. |
| [TryGetComponent](Component.TryGetComponent.md) | Gets the component of the specified type, if it exists. |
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
