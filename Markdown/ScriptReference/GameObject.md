---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.html"
source_sha256: 52f49970b242e26674e02efdf2d11021b8acb9e904c67239c53a722420d0d3a4
---

# GameObject

class in
UnityEngine

/

Inherits from:[Object](Object.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp

```

### Description

Base class for all objects that can exist in a scene. Add components to a GameObject to control its appearance and behavior.

The `GameObject` is the fundamental object type in Unity. Use `GameObject` to represent everything in your project, including characters, props, and scenery. A `GameObject` acts as a container for functional [components](Component.md) that determine how the GameObject looks and behaves.  
  
Any script that derives from [MonoBehaviour](MonoBehaviour.md) can be added to a `GameObject` as a component. Use the [Component.gameObject](Component-gameObject.md) property from your `MonoBehaviour` code to access the `GameObject` the component is attached to.  
  
`MonoBehaviour` [event functions](../Manual/event-functions.md) such as the regular per-frame `MonoBehaviour.Update` allow you to make the object responsive to events. To receive these event callbacks the `GameObject` must be active in the scene, which means both the `activeSelf` and `activeInHierarchy` properties must be `true`.  
  
You can create an empty `GameObject` from code by invoking one of the [constructors](GameObject-ctor.md). However, a more common method is to instantiate a `GameObject` in [Prefab](../Manual/Prefabs.md) form, with preconfigured components, property values, and child objects. For more information, refer to [Instantiating Prefabs at runtime](../Manual/instantiating-prefabs.md) in the Manual.  
  
You can modify many of the properties of this class in the Editor using the Inspector window. For a more comprehensive guide to using the GameObject class, refer to [GameObject](../Manual/class-GameObject.md) in the Manual.  
  
The following example creates a `GameObject` named "myExampleGO" and adds a component of type [AudioSource](AudioSource.md):

```csharp
  using UnityEngine;

  public class Example_GameObject : MonoBehaviour
  {
      private void Start()
      {
          GameObject myExampleGO = new GameObject("myExampleGO", typeof(AudioSource));
      }
  }
```

Additional resources: [Component](Component.md).

### Properties

| Property | Description |
| --- | --- |
| [activeInHierarchy](GameObject-activeInHierarchy.md) | The active state of the GameObject in the Scene hierarchy. True if active, false if inactive. (Read Only) |
| [activeSelf](GameObject-activeSelf.md) | The local active state of the GameObject. True if active, false if inactive. (Read Only) |
| [isStatic](GameObject-isStatic.md) | Whether there are any Static Editor Flags set for the GameObject. |
| [layer](GameObject-layer.md) | Integer identifying the layer the GameObject is assigned to. |
| [scene](GameObject-scene.md) | The Scene that contains the GameObject. |
| [sceneCullingMask](GameObject-sceneCullingMask.md) | The Scene culling mask defined for the GameObject. (Read Only) |
| [tag](GameObject-tag.md) | The tag assigned to the GameObject. |
| [transform](GameObject-transform.md) | The Transform attached to the GameObject (Read Only). |
| [transformHandle](GameObject-transformHandle.md) | The TransformHandle of the GameObject (Read Only). |

### Constructors

| Constructor | Description |
| --- | --- |
| [GameObject](GameObject-ctor.md) | Creates a new GameObject, with optional parameters to specify a name and set of components to attach. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddComponent](GameObject.AddComponent.md) | Adds a component of the specified type to the GameObject. |
| [BroadcastMessage](GameObject.BroadcastMessage.md) | Calls the specified method on every MonoBehaviour attached to the GameObject or any of its children. |
| [CompareTag](GameObject.CompareTag.md) | Checks if the specified tag is attached to the GameObject. |
| [GetComponent](GameObject.GetComponent.md) | Retrieves a reference to a component of the specified type, by providing the component type as a type parameter to the generic method. |
| [GetComponentAtIndex](GameObject.GetComponentAtIndex.md) | Retrieves a reference to a component at a specified index of the GameObject's array of components. |
| [GetComponentCount](GameObject.GetComponentCount.md) | Retrieves the total number of components currently attached to the GameObject. |
| [GetComponentInChildren](GameObject.GetComponentInChildren.md) | Retrieves a reference to a component of type T on the specified GameObject, or any child of the GameObject. |
| [GetComponentIndex](GameObject.GetComponentIndex.md) | Retrieves the index of the specified component in the array of components attached to the GameObject. |
| [GetComponentInParent](GameObject.GetComponentInParent.md) | Retrieves a reference to a component of type T on the specified GameObject, or any parent of the GameObject. |
| [GetComponents](GameObject.GetComponents.md) | Retrieves references to all components of type T on the specified GameObject. |
| [GetComponentsInChildren](GameObject.GetComponentsInChildren.md) | Retrieves references to all components of type T on the specified GameObject, and any child of the GameObject. |
| [GetComponentsInParent](GameObject.GetComponentsInParent.md) | Retrieves references to all components of type T on the specified GameObject, and any parent of the GameObject. |
| [SendMessage](GameObject.SendMessage.md) | Calls the specified method on every MonoBehaviour attached to the GameObject. |
| [SendMessageUpwards](GameObject.SendMessageUpwards.md) | Calls the specified method on every MonoBehaviour attached to the GameObject and on every ancestor of the behaviour. |
| [SetActive](GameObject.SetActive.md) | Activates or deactivates the GameObject locally, according to the value of the supplied parameter. |
| [TryGetComponent](GameObject.TryGetComponent.md) | Retrieves the component of the specified type, if it exists. |

### Static Methods

| Method | Description |
| --- | --- |
| [CreatePrimitive](GameObject.CreatePrimitive.md) | Creates a GameObject of the specified PrimtiveType with a mesh renderer and appropriate collider. |
| [Find](GameObject.Find.md) | Finds and returns a GameObject with the specified name or hierarchy path. |
| [FindGameObjectsWithTag](GameObject.FindGameObjectsWithTag.md) | Retrieves an array of all active GameObjects tagged with the specified tag. Returns an empty array if no GameObjects have the tag. |
| [FindWithTag](GameObject.FindWithTag.md) | Retrieves the first active GameObject tagged with the specified tag. Returns null if no GameObject has the tag. |
| [GetScene](GameObject.GetScene.md) | Retrieves the Scene which contains the GameObject with the specified instance ID. |
| [InstantiateGameObjects](GameObject.InstantiateGameObjects.md) | Creates a specified number of instances of a GameObject identified by its instance ID and populates NativeArrays with the instance IDs of the new GameObjects and their Transform components. |
| [SetGameObjectsActive](GameObject.SetGameObjectsActive.md) | Activates or deactivates multiple GameObjects identified by instance ID. |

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
