---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableDirector.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableDirector.html"
source_sha256: 697adbc66f2e72388e0b8ff72d89c6bee1739ec741482e709877c43cc179f971
---

# PlayableDirector

class in
UnityEngine.Playables

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.DirectorModule](UnityEngine.DirectorModule.md)

  

Implements interfaces:[IExposedPropertyTable](IExposedPropertyTable.md)

## Declaration

```csharp

```

### Description

Controls playback of [Playable](Playables.Playable.md) objects.

The PlayableDirector is primarily used by the [Timeline Package](https://docs.unity3d.com/Manual/com.unity.timeline.html) to handle bindings to scene objects and control playback of the [PlayableGraph](Playables.PlayableGraph.md).  
The PlayableDirector object builds a [PlayableGraph](Playables.PlayableGraph.md) from a [PlayableAsset](Playables.PlayableAsset.md). Once the graph is built, use the PlayableDirector to manage playback of the graph's [Playable](Playables.Playable.md). To control playback of the [PlayableGraph](Playables.PlayableGraph.md), use:

- [PlayableDirector.Play](Playables.PlayableDirector.Play.md)
- [PlayableDirector.Stop](Playables.PlayableDirector.Stop.md)
- [PlayableDirector.Pause](Playables.PlayableDirector.Pause.md)
- [PlayableDirector.Resume](Playables.PlayableDirector.Resume.md)

To be notified of playback state changes, subscribe to:

- [PlayableDirector.played](Playables.PlayableDirector-played.md)
- [PlayableDirector.paused](Playables.PlayableDirector-paused.md)
- [PlayableDirector.stopped](Playables.PlayableDirector-stopped.md)

To handle references between assets and scene objects, PlayableDirector implements [IExposedPropertyTable](IExposedPropertyTable.md). To set or get bindings, use:

- [PlayableDirector.SetGenericBinding](Playables.PlayableDirector.SetGenericBinding.md)
- [PlayableDirector.GetGenericBinding](Playables.PlayableDirector.GetGenericBinding.md)

Multiple PlayableDirectors can reference the same [PlayableAsset](Playables.PlayableAsset.md). When this occurs, each PlayableDirector creates its own independent [PlayableGraph](Playables.PlayableGraph.md) with its own scene bindings.  
  
The following example demonstrates how to use the Playable Director to bind scene objects to assets and how to control the Playable Graph.

```csharp
using System;
using UnityEngine;
using UnityEngine.Playables;
using Object = UnityEngine.Object;

[RequireComponent(typeof(PlayableDirector))]
public class PlayableDirectorSample : MonoBehaviour
{
    PlayableDirector m_Director;
    TestPlayableAsset m_TestAsset;

    void Start()
    {
        m_Director = gameObject.GetComponent<PlayableDirector>();
        m_TestAsset = ScriptableObject.CreateInstance<TestPlayableAsset>();
        m_Director.playableAsset = m_TestAsset;
        m_Director.SetGenericBinding(m_TestAsset, gameObject);
        BuildGraphAndPlay();
    }

    void BuildGraphAndPlay()
    {
        m_Director.RebuildGraph();
        if (m_Director.playableGraph.IsValid())
        {
            m_Director.Play();
        }
    }
}

[Serializable]
class TestBehaviour : PlayableBehaviour
{
    public override void OnPlayableCreate(Playable playable) { }

    public override void OnPlayableDestroy(Playable playable) { }
    public Object target { get; set; }
    public override void OnBehaviourPlay(Playable playable, FrameData info)
    {
        base.OnBehaviourPlay(playable, info);
        if (target != null)
        {
            Debug.Log($"{target.name}-{info.frameId}");
        }
    }
}

[Serializable]
class TestPlayableAsset : PlayableAsset
{
    public override Playable CreatePlayable(PlayableGraph graph, GameObject owner)
    {
        ScriptPlayable<TestBehaviour> behavior = ScriptPlayable<TestBehaviour>.Create(graph);
        var director = owner.GetComponent<PlayableDirector>();
        Object target = director.GetGenericBinding(this);
        behavior.GetBehaviour().target = target;
        return behavior;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [duration](Playables.PlayableDirector-duration.md) | The duration of the currently connected Playable in seconds. |
| [extrapolationMode](Playables.PlayableDirector-extrapolationMode.md) | Controls how the time is incremented when it goes beyond the duration of the playable. |
| [initialTime](Playables.PlayableDirector-initialTime.md) | The time at which the Playable should start when first played. |
| [playableAsset](Playables.PlayableDirector-playableAsset.md) | The PlayableAsset that is used to instantiate a playable for playback. |
| [playableGraph](Playables.PlayableDirector-playableGraph.md) | The PlayableGraph created by the PlayableDirector. |
| [playOnAwake](Playables.PlayableDirector-playOnAwake.md) | Whether the playable asset will start playing back as soon as the component awakes. |
| [state](Playables.PlayableDirector-state.md) | The current playing state of the component. (Read Only) |
| [time](Playables.PlayableDirector-time.md) | The component's current time. This value is incremented according to the PlayableDirector.timeUpdateMode when it is playing. You can also change this value manually. |
| [timeUpdateMode](Playables.PlayableDirector-timeUpdateMode.md) | Controls how time is incremented when playing back. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClearGenericBinding](Playables.PlayableDirector.ClearGenericBinding.md) | Clears the binding of a reference object. |
| [ClearReferenceValue](Playables.PlayableDirector.ClearReferenceValue.md) | Clears an exposed reference value. |
| [DeferredEvaluate](Playables.PlayableDirector.DeferredEvaluate.md) | Schedules the PlayableDirector to perform PlayableGraph.Evaluate on the PlayableGraph associated with the PlayableDirector.playableAsset on the next update. |
| [Evaluate](Playables.PlayableDirector.Evaluate.md) | Performs PlayableGraph.Evaluate on the PlayableGraph associated with the PlayableDirector.playableAsset at PlayableDirector.time. |
| [GetGenericBinding](Playables.PlayableDirector.GetGenericBinding.md) | Returns a binding to a reference object. |
| [GetReferenceValue](Playables.PlayableDirector.GetReferenceValue.md) | Retrieves an ExposedReference binding. |
| [Pause](Playables.PlayableDirector.Pause.md) | Pauses playback of the currently running playable. |
| [Play](Playables.PlayableDirector.Play.md) | Instatiates a Playable using the provided PlayableAsset and starts playback. |
| [RebindPlayableGraphOutputs](Playables.PlayableDirector.RebindPlayableGraphOutputs.md) | Rebinds each PlayableOutput of the PlayableGraph. |
| [RebuildGraph](Playables.PlayableDirector.RebuildGraph.md) | Discards the existing PlayableGraph and creates a new instance. |
| [Resume](Playables.PlayableDirector.Resume.md) | Resume playing a paused playable. |
| [SetGenericBinding](Playables.PlayableDirector.SetGenericBinding.md) | Sets the binding of a reference object from a PlayableBinding. |
| [SetReferenceValue](Playables.PlayableDirector.SetReferenceValue.md) | Sets an ExposedReference value. |
| [Stop](Playables.PlayableDirector.Stop.md) | Stops playback of the current Playable and destroys the corresponding graph. |

### Events

| Event | Description |
| --- | --- |
| [paused](Playables.PlayableDirector-paused.md) | Event that is raised when a PlayableDirector component has paused. |
| [played](Playables.PlayableDirector-played.md) | Event that is raised when a PlayableDirector component has begun playing. |
| [stopped](Playables.PlayableDirector-stopped.md) | Event that is raised when a PlayableDirector component has stopped. |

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
