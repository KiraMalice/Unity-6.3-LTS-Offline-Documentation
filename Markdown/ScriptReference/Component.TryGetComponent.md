---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Component.TryGetComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Component.TryGetComponent.html"
source_sha256: e53139abbb55c9e051378422eadbd5d6197651929c3b15c53bb869e9372241b7
---

# [Component](Component.md).TryGetComponent

## Declaration

```csharp
public bool TryGetComponent(out T component);
```

### Parameters

| Parameter | Description |
| --- | --- |
| component | The output argument that contains the component or `null`. |

### Returns

**bool**
Returns `true` if the component is found, `false` otherwise.

### Description

Gets the component of the specified type, if it exists.

`TryGetComponent` attempts to retrieve the component of type `T` on the same GameObject as the component it's called on. For more information on usage and behavior of the search, refer to [Component.GetComponent](Component.GetComponent.md). The difference between this and [Component.GetComponent](Component.GetComponent.md) is that `TryGetComponent` doesn't allocate in the Editor if the requested component doesn't exist.  
  
**Note**: This method doesn't search the hierarchy of parent or child GameObjects, but is confined to the GameObject the component it's called on is attached to. Because it only checks that GameObject, `TryGetComponent` returns the requested component whether the GameObject is active or inactive. The active state affects only the hierarchy-traversing methods such as [Component.GetComponentInChildren](Component.GetComponentInChildren.md), which take an `includeInactive` parameter.

```csharp
using UnityEngine;

public class TryGetComponentExample : MonoBehaviour
{
    void Start()
    {
        if (TryGetComponent<HingeJoint>(out HingeJoint hinge))
        {
            hinge.useSpring = false;
        }
    }
}
```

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
| component | The output argument that contains the component or `null`. |

### Returns

**bool**
Returns `true` if the component is found, `false` otherwise.

### Description

The non-generic version of this method.

This version of TryGetComponent is not as efficient as the Generic version (above), so you should only use it if necessary.
