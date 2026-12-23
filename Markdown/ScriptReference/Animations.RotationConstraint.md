---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.RotationConstraint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.RotationConstraint.html"
source_sha256: fe83efa44d28580ea6770efcd9d728915a9d00b76d2efc90ff88a976cb363408
---

# RotationConstraint

class in
UnityEngine.Animations

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

  

Implements interfaces:[IConstraint](Animations.IConstraint.md)

## Declaration

```csharp

```

### Description

Constrains the rotation of a GameObject based on the rotation of one or more sources.

Use this constraint to rotate a GameObject based on the rotation of other sources. For example, you can use this constraint to synchronize spinning gears in a machine. You can also adjust the weight of each source to influence whether the constrained GameObject follows the rotation of one source over another source.  
  
Refer to [Rotation Constraint Component](../Manual/class-RotationConstraint.md) for more details.  
  
Additional resources: [ConstraintSource](Animations.ConstraintSource.md), [ParentConstraint](Animations.ParentConstraint.md), [LookAtConstraint](Animations.LookAtConstraint.md).

```csharp
// This example uses a RotationConstraint to constrain the rotation of a GameObject based on two sources.
// Each source has an equal influence based on their assigned weight.

using UnityEngine;
using UnityEngine.Animations;

public class RotationConstraintExample : MonoBehaviour
{
    public Transform sourceA;
    public Transform sourceB;
    private RotationConstraint m_RotationConstraint;

    void Start()
    {
        m_RotationConstraint = gameObject.AddComponent<RotationConstraint>();

        ConstraintSource source1 = new ConstraintSource { sourceTransform = sourceA, weight = 0.5f };
        ConstraintSource source2 = new ConstraintSource { sourceTransform = sourceB, weight = 0.5f };

        m_RotationConstraint.AddSource(source1);
        m_RotationConstraint.AddSource(source2);

        m_RotationConstraint.constraintActive = true;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [constraintActive](Animations.RotationConstraint-constraintActive.md) | Activates or deactivates the constraint. |
| [locked](Animations.RotationConstraint-locked.md) | Locks the offset and rotation at rest. |
| [rotationAtRest](Animations.RotationConstraint-rotationAtRest.md) | The rotation used when the sources have a total weight of 0. |
| [rotationAxis](Animations.RotationConstraint-rotationAxis.md) | The axes affected by the RotationConstraint. |
| [rotationOffset](Animations.RotationConstraint-rotationOffset.md) | The offset from the constrained rotation. |
| [sourceCount](Animations.RotationConstraint-sourceCount.md) | The number of sources set on the component (read-only). |
| [weight](Animations.RotationConstraint-weight.md) | The weight of the constraint component. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddSource](Animations.RotationConstraint.AddSource.md) | Adds a constraint source. |
| [GetSource](Animations.RotationConstraint.GetSource.md) | Gets a constraint source by index. |
| [GetSources](Animations.RotationConstraint.GetSources.md) | Gets the list of sources. |
| [RemoveSource](Animations.RotationConstraint.RemoveSource.md) | Removes a source from the component. |
| [SetSource](Animations.RotationConstraint.SetSource.md) | Sets a source at a specified index. |
| [SetSources](Animations.RotationConstraint.SetSources.md) | Sets the list of sources on the component. |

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
