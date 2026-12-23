---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.Find.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.Find.html"
source_sha256: 3c14b73015e00166b448cff80041ca49e6087cdc8f2ad1aa74de515944dbb3a9
---

# [GameObject](GameObject.md).Find

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public static GameObject Find(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name or hierarchy path of the GameObject to find. |

### Description

Finds and returns a GameObject with the specified name or hierarchy path.

Only returns active GameObjects. Returns `null` if no GameObject with `name` exists. If `name` contains a `/` character, it is treated as a path to the GameObject in the Hierarchy window. If there are multiple GameObjects with the same name, the recommended best practice is to not use this method.   
  
If a path starts with `/`, the first object in the path must not have any parents in the Hierarchy view. Paths that don't start with a `/` can start from a child GameObject. For example, if there is a GameObject named Hand which is a child of Arm which is a child of Monster, you can find it with `/Monster/Arm/Hand` or `Arm/Hand` but not `/Arm/Hand`.  
  
`GameObject.Find` causes significant performance degradation at scale and is not recommended for performance-critical code, especially in [MonoBehaviour.Update](MonoBehaviour.Update.md). `Find` searches the entire scene and if the game is running with multiple scenes, it searches all of them. The search is linear, checking each GameObject one by one and, in the case of a path, traversing the hierarchy. The result is not cached automatically and every call performs the full search again.  
  
The more GameObjects you have and the more frequently you call `GameObject.Find`, the greater the impact on your application's performance. Instead, cache the result in a member variable at startup, or use [GameObject.FindWithTag](GameObject.FindWithTag.md).  
  
To find a child GameObject, it's often preferable to use [Transform.Find](Transform.Find.md), which only searches the children of the specific transform rather than the whole scene.

```csharp
using UnityEngine;
using System.Collections;

// This returns the GameObject named Hand in one of the Scenes.

public class ExampleClass : MonoBehaviour
{
    public GameObject hand;

    void Example()
    {
        // This returns the GameObject named Hand.
        hand = GameObject.Find("Hand");

        // This returns the GameObject named Hand.
        // Hand must not have a parent in the Hierarchy view.
        hand = GameObject.Find("/Hand");

        // This returns the GameObject named Hand,
        // which is a child of Arm > Monster.
        // Monster must not have a parent in the Hierarchy view.
        hand = GameObject.Find("/Monster/Arm/Hand");

        // This returns the GameObject named Hand,
        // which is a child of Arm > Monster.
        // Monster can have a parent in the Hierarchy view.
        hand = GameObject.Find("Monster/Arm/Hand");
    }
}
```

`GameObject.Find` is useful for automatically connecting references to other objects at load time; for example, inside [MonoBehaviour.Awake](MonoBehaviour.Awake.md) or [MonoBehaviour.Start](MonoBehaviour.Start.md).  
  
A common pattern is to assign a GameObject to a variable inside [MonoBehaviour.Start](MonoBehaviour.Start.md), and use the variable in [MonoBehaviour.Update](MonoBehaviour.Update.md).

```csharp
using UnityEngine;
using System.Collections;

// Find the GameObject named Hand and rotate it every frame

public class ExampleClass : MonoBehaviour
{
    private GameObject hand;

    void Start()
    {
        hand = GameObject.Find("/Monster/Arm/Hand");
    }

    void Update()
    {
        hand.transform.Rotate(0, 100 * Time.deltaTime, 0);
    }
}
```

Additional resources: [GameObject.FindGameObjectsWithTag](GameObject.FindGameObjectsWithTag.md)
