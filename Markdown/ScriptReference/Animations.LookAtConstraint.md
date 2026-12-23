---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.LookAtConstraint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.LookAtConstraint.html"
source_sha256: 2f62cf919541f2cfe47bffed2b39cf04a5d786b5e168d290475b3661a300f175
---

# LookAtConstraint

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

Constrains the orientation of a GameObject based on the position of one or more sources.

This constraint is similar to [AimConstraint](Animations.AimConstraint.md) but is meant for constraining a [Camera](Camera.md). Use this constraint to point a [Camera](Camera.md) towards other sources. You can also adjust the weight of each source to influence whether the [Camera](Camera.md) points more towards one source over another source.   
  
Make sure you use `LookAtConstraint` properties to align the orientation of the constraint. Otherwise, the constrained [Camera](Camera.md) might point in the wrong direction.  
  
Refer to [Look At Constraint Component](../Manual/class-LookAtConstraint.md) for more details.  
  
Additional resources: [ConstraintSource](Animations.ConstraintSource.md), [AimConstraint](Animations.AimConstraint.md), [ParentConstraint](Animations.ParentConstraint.md).

```csharp
// This example uses a LookAtConstraint to point a GameObject towards two sources. 
// The first source has a greater influence than the second source based on their assigned weight.

using UnityEngine;
using UnityEngine.Animations;

public class LookAtExample : MonoBehaviour
{
    public Transform sourceA;
    public Transform sourceB;
    private LookAtConstraint m_LookAtConstraint;

    void Start()
    {
        m_LookAtConstraint = gameObject.AddComponent<LookAtConstraint>();

        ConstraintSource source1 = new ConstraintSource { sourceTransform = sourceA, weight = 0.6f };
        ConstraintSource source2 = new ConstraintSource { sourceTransform = sourceB, weight = 0.4f };

        m_LookAtConstraint.AddSource(source1);
        m_LookAtConstraint.AddSource(source2);

        m_LookAtConstraint.constraintActive = true;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [constraintActive](Animations.LookAtConstraint-constraintActive.md) | Activates or deactivates the constraint. |
| [locked](Animations.LookAtConstraint-locked.md) | Locks the offset and rotation at rest. |
| [roll](Animations.LookAtConstraint-roll.md) | The rotation angle along the z axis of the object. The constraint uses this property to calculate the world up vector when Animations.LookAtConstraint.UseUpObject is false. |
| [rotationAtRest](Animations.LookAtConstraint-rotationAtRest.md) | The rotation used when the sources have a total weight of 0. |
| [rotationOffset](Animations.LookAtConstraint-rotationOffset.md) | Represents an offset from the constrained orientation. |
| [sourceCount](Animations.LookAtConstraint-sourceCount.md) | The number of sources set on the component (Read Only). |
| [useUpObject](Animations.LookAtConstraint-useUpObject.md) | Determines how the up vector is calculated. |
| [weight](Animations.LookAtConstraint-weight.md) | The weight of the constraint component. |
| [worldUpObject](Animations.LookAtConstraint-worldUpObject.md) | The world up object, used to calculate the world up vector when Animations.LookAtConstraint.UseUpObject is true. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddSource](Animations.LookAtConstraint.AddSource.md) | Adds a constraint source. |
| [GetSource](Animations.LookAtConstraint.GetSource.md) | Gets a constraint source by index. |
| [GetSources](Animations.LookAtConstraint.GetSources.md) | Gets the list of sources. |
| [RemoveSource](Animations.LookAtConstraint.RemoveSource.md) | Removes a source from the component. |
| [SetSource](Animations.LookAtConstraint.SetSource.md) | Sets a source at a specified index. |
| [SetSources](Animations.LookAtConstraint.SetSources.md) | Sets the list of sources on the component. |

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
