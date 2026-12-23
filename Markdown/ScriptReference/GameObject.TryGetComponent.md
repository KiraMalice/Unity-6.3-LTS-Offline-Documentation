---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.TryGetComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.TryGetComponent.html"
source_sha256: 8f55234ea9019a79b0c0b16ab442c73e106ddeebdd95b79e74101845fa5e715a
---

# [GameObject](GameObject.md).TryGetComponent

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public bool TryGetComponent(out T component);
```

### Parameters

| Parameter | Description |
| --- | --- |
| component | The `out` parameter that contains the component or `null`. |

### Returns

**bool**
Returns `true` if the component is found, `false` otherwise.

### Description

Retrieves the component of the specified type, if it exists.

`TryGetComponent` attempts to retrieve the component of the given type. The difference between this and [GameObject.GetComponent](GameObject.GetComponent.md) is that this method doesn't allocate memory in the Editor when the requested component does not exist.   
  
**Note**: This method doesn't search the hierarchy of parent or child GameObjects, but is confined to the GameObject itself. Because it only checks that GameObject, `TryGetComponent` returns the requested component whether the GameObject is active or inactive. The active state affects only the hierarchy-traversing methods such as [GameObject.GetComponentInChildren](GameObject.GetComponentInChildren.md), which take an `includeInactive` parameter.

```csharp
using UnityEngine;

public class TryGetComponentExample : MonoBehaviour
{
 
    public GameObject objectToCheck;

    void Start()
    {
        if (objectToCheck.TryGetComponent<HingeJoint>(out HingeJoint hinge))
        {
            hinge.useSpring = false;
        }
    }
}
```

Additional resources: [Component](Component.md), [GameObject.GetComponent](GameObject.GetComponent.md)

---

## Declaration

```csharp
public bool TryGetComponent(Type type,
out Component component);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | The type of component to search for. |
| component | The `out` parameter that will contain the component or `null`. |

### Returns

**bool**
Returns `true` if the component is found, `false` otherwise.

### Description

The non-generic version of this method.

This version of `TryGetComponent` is not as efficient as the Generic version (above), so you should only use it if necessary.
