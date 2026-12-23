---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.BlendTree.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.BlendTree.html"
source_sha256: b15ab198720440325b4edf66e7529964b435d3a4ddffad745a4b54b6d23385e2
---

# BlendTree

class in
UnityEditor.Animations

/

Inherits from:[Motion](Motion.md)

## Declaration

```csharp

```

### Description

Blend trees are used to blend continuously animation between their children. They can either be 1D or 2D.

### Properties

| Property | Description |
| --- | --- |
| [blendParameter](Animations.BlendTree-blendParameter.md) | Parameter that is used to compute the blending weight of the children in 1D blend trees or on the X axis of a 2D blend tree. |
| [blendParameterY](Animations.BlendTree-blendParameterY.md) | Parameter that is used to compute the blending weight of the children on the Y axis of a 2D blend tree. |
| [blendType](Animations.BlendTree-blendType.md) | The Blending type can be either 1D or different types of 2D. |
| [children](Animations.BlendTree-children.md) | A copy of the list of the blend tree child motions. |
| [maxThreshold](Animations.BlendTree-maxThreshold.md) | Sets the maximum threshold that will be used by the ChildMotion. Only used when useAutomaticThresholds is true. |
| [minThreshold](Animations.BlendTree-minThreshold.md) | Sets the minimum threshold that will be used by the ChildMotion. Only used when useAutomaticThresholds is true. |
| [useAutomaticThresholds](Animations.BlendTree-useAutomaticThresholds.md) | When active, the children's thresholds are automatically spread between 0 and 1. |

### Public Methods

| Method | Description |
| --- | --- |
| [AddChild](Animations.BlendTree.AddChild.md) | Utility function to add a child motion to a blend trees. |
| [CreateBlendTreeChild](Animations.BlendTree.CreateBlendTreeChild.md) | Utility function to add a child blend tree to a blend tree. |
| [RemoveChild](Animations.BlendTree.RemoveChild.md) | Utility function to remove the child of a blend tree. |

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
