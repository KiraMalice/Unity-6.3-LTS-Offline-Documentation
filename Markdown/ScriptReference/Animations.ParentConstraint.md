---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ParentConstraint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ParentConstraint.html"
source_sha256: d4631921f467022bb7c7701e268c08a74705c8a2983aefb4710ead1894c18bd4
---

# ParentConstraint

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

Constrains the transformation of a GameObject based on the position and rotation of one or more sources.

Use this constraint to move and rotate a GameObject based on the position and rotation of other sources. For example, you can use this constraint to place a sword in the hand of a character. You can also adjust the weight of each source to influence whether the constrained GameObject follows the position and rotation of one source over another source.  
  
Refer to [Parent Constraint Component](../Manual/class-ParentConstraint.md) for more details.  
  
Additional resources: [ConstraintSource](Animations.ConstraintSource.md), [LookAtConstraint](Animations.LookAtConstraint.md), [AimConstraint](Animations.AimConstraint.md).

```csharp
// This example uses a ParentConstraint to constrain a GameObject based on the position and rotation of two sources. 
// The first source has a greater influence than the second source based on their assigned weight.

using UnityEngine;
using UnityEngine.Animations;

public class ParentConstraintExample : MonoBehaviour
{
    public Transform sourceA;
    public Transform sourceB;
    private ParentConstraint m_ParentConstraint;

    void Start()
    {
        m_ParentConstraint = gameObject.AddComponent<ParentConstraint>();

        ConstraintSource source1 = new ConstraintSource { sourceTransform = sourceA, weight = 0.6f };
        ConstraintSource source2 = new ConstraintSource { sourceTransform = sourceB, weight = 0.4f };

        m_ParentConstraint.AddSource(source1);
        m_ParentConstraint.AddSource(source2);

        m_ParentConstraint.constraintActive = true;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [constraintActive](Animations.ParentConstraint-constraintActive.md) | Activates or deactivates the constraint. |
| [locked](Animations.ParentConstraint-locked.md) | Locks the offsets and position (translation and rotation) at rest. |
| [rotationAtRest](Animations.ParentConstraint-rotationAtRest.md) | The rotation used when the sources have a total weight of 0. |
| [rotationAxis](Animations.ParentConstraint-rotationAxis.md) | The rotation axes affected by the ParentConstraint. |
| [rotationOffsets](Animations.ParentConstraint-rotationOffsets.md) | The rotation offsets from the constrained orientation. |
| [sourceCount](Animations.ParentConstraint-sourceCount.md) | The number of sources set on the component (read-only). |
| [translationAtRest](Animations.ParentConstraint-translationAtRest.md) | The position of the object in local space, used when the sources have a total weight of 0. |
| [translationAxis](Animations.ParentConstraint-translationAxis.md) | The translation axes affected by the ParentConstraint. |
| [translationOffsets](Animations.ParentConstraint-translationOffsets.md) | The translation offsets from the constrained orientation. |
| [weight](Animations.ParentConstraint-weight.md) | The weight of the constraint component. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddSource](Animations.ParentConstraint.AddSource.md) | Adds a constraint source. |
| [GetRotationOffset](Animations.ParentConstraint.GetRotationOffset.md) | Gets the rotation offset associated with a source by index. |
| [GetSource](Animations.ParentConstraint.GetSource.md) | Gets a constraint source by index. |
| [GetSources](Animations.ParentConstraint.GetSources.md) | Gets the list of sources. |
| [GetTranslationOffset](Animations.ParentConstraint.GetTranslationOffset.md) | Gets the rotation offset associated with a source by index. |
| [RemoveSource](Animations.ParentConstraint.RemoveSource.md) | Removes a source from the component. |
| [SetRotationOffset](Animations.ParentConstraint.SetRotationOffset.md) | Sets the rotation offset associated with a source by index. |
| [SetSource](Animations.ParentConstraint.SetSource.md) | Sets a source at a specified index. |
| [SetSources](Animations.ParentConstraint.SetSources.md) | Sets the list of sources on the component. |
| [SetTranslationOffset](Animations.ParentConstraint.SetTranslationOffset.md) | Sets the translation offset associated with a source by index. |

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
