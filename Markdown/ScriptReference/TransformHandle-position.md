---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle-position.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle-position.html"
source_sha256: 43e40ed8c56484647d1eea7773b47a93032097bd7211e657e5fbbecc1147adca
---

# [TransformHandle](TransformHandle.md).position

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public Vector3 position;
```

### Description

The world space position of the Transform.

The [position](TransformHandle-position.md) property of a [GameObject](GameObject.md)’s [Transform](Transform.md), which is accessible in the Unity Editor and through scripts. Alter this value to move a [GameObject](GameObject.md). Get this value to locate the [GameObject](GameObject.md) in 3D world space.  
  
For more information about the position and axis, refer to [struct-TransformHandle](../Manual/struct-TransformHandle.md).  
  
You need to instantiate the object in the scene so that it can move on change. Prefab assets are still [GameObject](GameObject.md), but they are not instantiated. For this reason, Unity doesn't use the data from the [TransformHandle](TransformHandle.md) [position](TransformHandle-position.md) of the root asset of the Prefab hierarchy.

```csharp
using UnityEngine;

public class ExampleClass : MonoBehaviour
{
    //movement speed in units per second
    private float movementSpeed = 5f;

    void Update()
    {
        //get the Input from Horizontal axis
        float horizontalInput = Input.GetAxis("Horizontal");
        //get the Input from Vertical axis
        float verticalInput = Input.GetAxis("Vertical");

        TransformHandle thisTransformHandle = transformHandle;

        //update the position
        thisTransformHandle.position = thisTransformHandle.position + new Vector3(horizontalInput * movementSpeed * Time.deltaTime, verticalInput * movementSpeed * Time.deltaTime, 0);

        //output to log the position change
        Debug.Log(thisTransformHandle.position);
    }
}
```

This example gets the Input from Horizontal and Vertical axes and moves the GameObject up/down or left/right by changing its position.  
  
Another example:

```csharp
using UnityEngine;

public class ExampleClass2 : MonoBehaviour
{
    //movement speed in units per second
    private float distance = 5f;
    public GameObject prefabToInstantiate;

    void Start()
    {
        if (prefabToInstantiate != null)
            InstantiateAbove(prefabToInstantiate);
    }

    void InstantiateAbove(GameObject prefab)
    {
        //instantiate above at the given distance
        Vector3 offset = new Vector3(0, distance, 0);
        GameObject.Instantiate(prefab, transformHandle.position + offset, Quaternion.identity);
    }
}
```

This example instantiates the given prefab 5 units above the position of the GameObject using this script.
