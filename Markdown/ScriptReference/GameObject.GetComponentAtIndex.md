---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.GetComponentAtIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.GetComponentAtIndex.html"
source_sha256: 46dc480ad918ee7c3e42f2b3428e19bb2714f1b950c22d40438f23a8d5814003
---

# [GameObject](GameObject.md).GetComponentAtIndex

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public Component GetComponentAtIndex(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index position in the array of components at which to find the requested object. |

### Returns

**Component**
A reference to a component at the specified index. If no component is found at the specified index, returns `null`.

### Description

Retrieves a reference to a component at a specified index of the GameObject's array of components.

Using `GetComponentAtIndex` is a stable way to access components on a GameObject because the index of a component stays the same unless components are added or removed.  
  
An example use case for this is during UI development. This method throws an exception if the index is out of bounds. Refer to [GameObject.GetComponentCount](GameObject.GetComponentCount.md) for more information.

```csharp
using UnityEngine;

public class GetComponentAtIndexExample : MonoBehaviour
{
    public GameObject otherGameObject;

    void Start()
    {
        HingeJoint hinge = otherGameObject.GetComponentAtIndex(5) as HingeJoint;

        if (hinge != null)
        {
            hinge.useSpring = false;
        }
    }
}
```

Additional resources: [Component](Component.md), [GameObject.GetComponents](GameObject.GetComponents.md)

---

## Declaration

```csharp
public T GetComponentAtIndex(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index position in the array of components at which to find the requested object. |

### Returns

**T**
A reference to a component of type `T` at the specified index. If no component is found at the specified index, returns `null`.

### Description

Retrieves a reference to a component of type T at a specific index on the specified GameObject.

Using `GetComponentAtIndex` is a stable way to access components on a GameObject because the index of a component stays the same unless components are added or removed.  
  
An example use case for this is during UI development. This method throws an exception if the index is out of bounds.  
  
Additional resources: [GameObject.GetComponentCount](GameObject.GetComponentCount.md)

```csharp
using UnityEngine;

public class GetTComponentAtIndexExample : MonoBehaviour
{
    public GameObject otherGameObject;

    void Start()
    {
        HingeJoint hinge = otherGameObject.GetComponentAtIndex<HingeJoint>(5);

        if (hinge != null)
        {
            hinge.useSpring = false;
        }
    }
}
```

Additional resources: [Component](Component.md), [GameObject.GetComponents](GameObject.GetComponents.md)
