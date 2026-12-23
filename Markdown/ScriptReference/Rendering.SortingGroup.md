---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.SortingGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.SortingGroup.html"
source_sha256: 11ef392819aa0a8468b4b25ef257e7ec00df4943cda4b39f90ea3b21942139ff
---

# SortingGroup

class in
UnityEngine.Rendering

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Adding a SortingGroup component to a GameObject will ensure that all Renderers within the GameObject's descendants will be sorted and rendered together.

A common use case for having a SortingGroup is to create complex 2D characters that are made up of multiple [SpriteRenderer](SpriteRenderer.md)s. When several clones of such a character overlap, their individual body parts might not be sorted properly resulting in a visual glitch where the the body parts interleave. For example, the hands of two characters might be sorted in front of their bodies, where you would expect one entire character to be drawn in front of the other character. The SortingGroup component solves this by ensuring the entire branch of the character are sorted and rendered together.  
  
The descendants of the SortingGroup are sorted using the same [SortingLayer](SortingLayer.md) and [Renderer.sortingOrder](Renderer-sortingOrder.md). However, they are only sorted against other descendants of the SortingGroup and not with any renderers outside of it. This allows you to reuse the same [SortingLayer](SortingLayer.md)s (for example, "Hands", "Torso"...) to sort body parts while ensuring they never interleave with other clones of the character.  
  
The SortingGroups, together with other renderers, are sorted using the [SortingLayer](SortingLayer.md) and [Renderer.sortingOrder](Renderer-sortingOrder.md). Additionally, they can be nested within other SortingGroups. This is useful if you have branches of descendants that should not be mixed up i.e. the "Left Hand" vs the "Right Hand" hierarchy branches.  
  
The maximum number of sorting groups and renderers is 4096.

### Properties

| Property | Description |
| --- | --- |
| [sortAtRoot](Rendering.SortingGroup-sortAtRoot.md) | Ignores any parent SortingGroup and sorts this and its descendant Renderers against other Renderers at the root level. |
| [sortingLayerID](Rendering.SortingGroup-sortingLayerID.md) | Unique ID of the Renderer's sorting layer. |
| [sortingLayerName](Rendering.SortingGroup-sortingLayerName.md) | Name of the Renderer's sorting layer. |
| [sortingOrder](Rendering.SortingGroup-sortingOrder.md) | Renderer's order within a sorting layer. |

### Static Methods

| Method | Description |
| --- | --- |
| [UpdateAllSortingGroups](Rendering.SortingGroup.UpdateAllSortingGroups.md) | Updates all Sorting Group immediately. |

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
