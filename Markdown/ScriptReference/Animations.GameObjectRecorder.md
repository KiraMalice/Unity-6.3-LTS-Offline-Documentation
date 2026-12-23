---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GameObjectRecorder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GameObjectRecorder.html"
source_sha256: d077c87d7c4d2f0875798c8ca20435687da115eb23c5ac7245ec61d906e6ddda
---

# GameObjectRecorder

class in
UnityEditor.Animations

/

Inherits from:[Object](Object.md)

## Declaration

```csharp

```

### Description

Records the changing properties of a [GameObject](GameObject.md) as the Scene runs and saves the information into an [AnimationClip](AnimationClip.md).

This class binds [GameObject](GameObject.md) properties, records their values as they change in the running Scene, and saves the result in an [AnimationClip](AnimationClip.md). The recorded GameObject is called [root](Animations.GameObjectRecorder-root.md) in the class, and you can also bind the properties of any child of [root](Animations.GameObjectRecorder-root.md).  
  
See the following code example on how this class can be implemented and to set what gets recorded.

```csharp
using UnityEngine;
using UnityEditor.Animations;

public class RecordTransformHierarchy : MonoBehaviour
{
    public AnimationClip clip;

    private GameObjectRecorder m_Recorder;

    void Start()
    {
        // Create recorder and record the script GameObject.
        m_Recorder = new GameObjectRecorder(gameObject);

        // Bind all the Transforms on the GameObject and all its children.
        m_Recorder.BindComponentsOfType<Transform>(gameObject, true);
    }

    void LateUpdate()
    {
        if (clip == null)
            return;

        // Take a snapshot and record all the bindings values for this frame.
        m_Recorder.TakeSnapshot(Time.deltaTime);
    }

    void OnDisable()
    {
        if (clip == null)
            return;

        if (m_Recorder.isRecording)
        {
            // Save the recorded session to the clip.
            m_Recorder.SaveToClip(clip);
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [currentTime](Animations.GameObjectRecorder-currentTime.md) | Returns the current time of the recording. (Read Only) |
| [isRecording](Animations.GameObjectRecorder-isRecording.md) | Returns true when the recorder is recording. (Read Only) |
| [root](Animations.GameObjectRecorder-root.md) | The GameObject root of the animated hierarchy. (Read Only) |

### Constructors

| Constructor | Description |
| --- | --- |
| [GameObjectRecorder](Animations.GameObjectRecorder-ctor.md) | Create a new GameObjectRecorder. |

### Public Methods

| Method | Description |
| --- | --- |
| [Bind](Animations.GameObjectRecorder.Bind.md) | Binds a GameObject's property as defined by EditorCurveBinding. |
| [BindAll](Animations.GameObjectRecorder.BindAll.md) | Adds bindings for all of target's properties, and also for all the target's children if recursive is true. |
| [BindComponent](Animations.GameObjectRecorder.BindComponent.md) | Adds bindings for all the properties of component. |
| [BindComponentsOfType](Animations.GameObjectRecorder.BindComponentsOfType.md) | Adds bindings for all the properties of the first component of type T found in target, and also for all the target's children if recursive is true. |
| [GetBindings](Animations.GameObjectRecorder.GetBindings.md) | Returns an array of all the bindings added to the recorder. |
| [ResetRecording](Animations.GameObjectRecorder.ResetRecording.md) | Reset the recording. |
| [SaveToClip](Animations.GameObjectRecorder.SaveToClip.md) | Saves recorded animation to a destination clip. |
| [TakeSnapshot](Animations.GameObjectRecorder.TakeSnapshot.md) | Forwards the animation by dt seconds, then record the values of the added bindings. |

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
