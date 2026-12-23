---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ScaleConstraint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ScaleConstraint.html"
source_sha256: 76743e468b6e544ac99b6c12bfacbadae36ad0dc1ee9e55aef18b3850622d476
---

# ScaleConstraint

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

Constrains the scale of a GameObject based on the scale of one or more sources.

Use this constraint to scale a GameObject based on the scale of other sources. For example, use this constraint to scale UI elements based on the scale of a viewport. You can also adjust the weight of each source to influence whether the constrained GameObject follows the scale of one source over another source.  
  
Refer to [Scale Constraint Component](../Manual/class-ScaleConstraint.md) for more details.  
  
Additional resources: [ConstraintSource](Animations.ConstraintSource.md), [RotationConstraint](Animations.RotationConstraint.md), [PositionConstraint](Animations.PositionConstraint.md).

```csharp
// This example uses a ScaleConstraint to constrain the scale of a GameObject based on two sources.
// The first source has a greater influence than the second source based on their assigned weight.

using UnityEngine;
using UnityEngine.Animations;

public class ScaleConstraintExample : MonoBehaviour
{
    public Transform sourceA;
    public Transform sourceB;
    private ScaleConstraint m_ScaleConstraint;

    void Start()
    {
        m_ScaleConstraint = gameObject.AddComponent<ScaleConstraint>();

        ConstraintSource source1 = new ConstraintSource { sourceTransform = sourceA, weight = 0.7f };
        ConstraintSource source2 = new ConstraintSource { sourceTransform = sourceB, weight = 0.3f };

        m_ScaleConstraint.AddSource(source1);
        m_ScaleConstraint.AddSource(source2);

        m_ScaleConstraint.constraintActive = true;
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [constraintActive](Animations.ScaleConstraint-constraintActive.md) | Activates or deactivates the constraint. |
| [locked](Animations.ScaleConstraint-locked.md) | Locks the offset and scale at rest. |
| [scaleAtRest](Animations.ScaleConstraint-scaleAtRest.md) | The scale used when the sources have a total weight of 0. |
| [scaleOffset](Animations.ScaleConstraint-scaleOffset.md) | The offset from the constrained scale. |
| [scalingAxis](Animations.ScaleConstraint-scalingAxis.md) | The axes affected by the ScaleConstraint. |
| [sourceCount](Animations.ScaleConstraint-sourceCount.md) | The number of sources set on the component (read-only). |
| [weight](Animations.ScaleConstraint-weight.md) | The weight of the constraint component. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddSource](Animations.ScaleConstraint.AddSource.md) | Adds a constraint source. |
| [GetSource](Animations.ScaleConstraint.GetSource.md) | Gets a constraint source by index. |
| [GetSources](Animations.ScaleConstraint.GetSources.md) | Gets the list of sources. |
| [RemoveSource](Animations.ScaleConstraint.RemoveSource.md) | Removes a source from the component. |
| [SetSource](Animations.ScaleConstraint.SetSource.md) | Sets a source at a specified index. |
| [SetSources](Animations.ScaleConstraint.SetSources.md) | Sets the list of sources on the component. |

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
