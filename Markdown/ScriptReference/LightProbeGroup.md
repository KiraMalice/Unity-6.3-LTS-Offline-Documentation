---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbeGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbeGroup.html"
source_sha256: 3783a16b83294d6ff305c33ad30d45d00a5396943dd9e901dfc5ec0e9205893a
---

# LightProbeGroup

class in
UnityEngine

/

Inherits from:[Behaviour](Behaviour.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

[Switch to Manual](../Manual/class-LightProbeGroup.md "Go to LightProbeGroup Component in the Manual")

## Declaration

```csharp

```

### Description

Specifies where and how to bake a list of light probes.

Light Probe Groups act only as input for Unity’s light baking system and have no direct impact on rendering.  
  
Light Probe Groups do not affect probes used by other systems such as Reflection Probes or the Adaptive Probe Volumes.  
  
Additional resources: [LightProbes](LightProbes.md).

```csharp
using System.Collections.Generic;
using UnityEngine;

// This script generates uniform grids of light probes. Add it to a game
// object and use the context menu of the script to update the positions
// of the probes in the associated Light Probe Group.
[RequireComponent(typeof(LightProbeGroup))]
public class ProbePlacement : MonoBehaviour
{
    public uint SizeX = 8;
    public uint SizeY = 4;
    public uint SizeZ = 4;

    [ContextMenu("Update Positions")]
    void Place()
    {
        var positions = new List<Vector3>();
        for (uint x = 0; x < SizeX; x++)
        {
            for (uint y = 0; y < SizeY; y++)
            {
                for (uint z = 0; z < SizeZ; z++)
                {
                    positions.Add(new Vector3(x, y, z));
                }
            }
        }
        gameObject.GetComponent<LightProbeGroup>().probePositions = positions.ToArray();
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [dering](LightProbeGroup-dering.md) | Removes ringing from probes if enabled (Editor only). |
| [probePositions](LightProbeGroup-probePositions.md) | Editor only function to access and modify probe positions. |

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
