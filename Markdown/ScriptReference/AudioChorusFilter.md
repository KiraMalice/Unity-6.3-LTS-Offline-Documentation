---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AudioChorusFilter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AudioChorusFilter.html"
source_sha256: bd9af310fa6c894120f225f2f3307c1a3906807bb77169c3ed5a1d8ec7cd8122
---

# AudioChorusFilter

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

[Switch to Manual](../Manual/class-AudioChorusFilter.md "Go to AudioChorusFilter Component in the Manual")

## Declaration

```csharp

```

### Description

The Audio Chorus Filter takes an Audio Clip and processes it creating a chorus effect.

The chorus effect modulates the original sound by a sinusoid low frequency oscillator (LFO). The output sounds like there are multiple sources emitting the same sound with slight variations (resembling a choir).  
  
Additional resources: [Audio Chorus Filter](../Manual/class-AudioChorusFilter.md) information.

### Properties

| Property | Description |
| --- | --- |
| [delay](AudioChorusFilter-delay.md) | Chorus delay in ms. 0.1 to 100.0. Default = 40.0 ms. |
| [depth](AudioChorusFilter-depth.md) | Chorus modulation depth. 0.0 to 1.0. Default = 0.03. |
| [dryMix](AudioChorusFilter-dryMix.md) | Volume of original signal to pass to output. 0.0 to 1.0. Default = 0.5. |
| [rate](AudioChorusFilter-rate.md) | Chorus modulation rate in hz. 0.0 to 20.0. Default = 0.8 hz. |
| [wetMix1](AudioChorusFilter-wetMix1.md) | Volume of 1st chorus tap. 0.0 to 1.0. Default = 0.5. |
| [wetMix2](AudioChorusFilter-wetMix2.md) | Volume of 2nd chorus tap. This tap is 90 degrees out of phase of the first tap. 0.0 to 1.0. Default = 0.5. |
| [wetMix3](AudioChorusFilter-wetMix3.md) | Volume of 3rd chorus tap. This tap is 90 degrees out of phase of the second tap. 0.0 to 1.0. Default = 0.5. |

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
