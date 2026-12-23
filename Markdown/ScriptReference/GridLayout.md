---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GridLayout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GridLayout.html"
source_sha256: 5caf3d9adbe0f78bc858730916f1492e13dcd52d2e93734641e583b1f3f0f35b
---

# GridLayout

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

## Declaration

```csharp

```

### Description

An abstract class that defines a grid layout.

Additional resources: [Grid](Grid.md).

### Properties

| Property | Description |
| --- | --- |
| [cellGap](GridLayout-cellGap.md) | The size of the gap between each cell in the layout. |
| [cellLayout](GridLayout-cellLayout.md) | Cell shape and packing that this layout uses when converting between cell and local space. |
| [cellSize](GridLayout-cellSize.md) | The size of each cell in the layout. |
| [cellSwizzle](GridLayout-cellSwizzle.md) | Cell swizzle order that this layout applies when converting cell positions to local space. |

### Public Methods

| Method | Description |
| --- | --- |
| [CellToLocal](GridLayout.CellToLocal.md) | Converts a cell position to local position space. |
| [CellToLocalInterpolated](GridLayout.CellToLocalInterpolated.md) | Converts an interpolated cell position in floats to local position space. |
| [CellToWorld](GridLayout.CellToWorld.md) | Converts a cell position to world position space. |
| [GetBoundsLocal](GridLayout.GetBoundsLocal.md) | Returns the local bounds for a cell at the location. |
| [GetLayoutCellCenter](GridLayout.GetLayoutCellCenter.md) | Get the default center coordinate of a cell for the set layout of the Grid. |
| [LocalToCell](GridLayout.LocalToCell.md) | Converts a local position to cell position. |
| [LocalToCellInterpolated](GridLayout.LocalToCellInterpolated.md) | Converts a local position to cell position. |
| [LocalToWorld](GridLayout.LocalToWorld.md) | Converts a local position to world position. |
| [WorldToCell](GridLayout.WorldToCell.md) | Converts a world position to cell position. |
| [WorldToLocal](GridLayout.WorldToLocal.md) | Converts a world position to local position. |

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
