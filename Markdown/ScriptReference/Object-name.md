---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object-name.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object-name.html"
source_sha256: 1fa718c2c3f1ac78d79074d14209cd008b7a28dc4947c2e43816b8ec09d23671
---

# [Object](Object.md).name

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
public string name;
```

### Description

The name of the object.

Components share the same name with the game object and all attached components. If a class derives from MonoBehaviour it inherits the "name" field from [MonoBehaviour](MonoBehaviour.md). If this class is also attached to GameObject, then "name" field is set to the name of that GameObject.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject exampleOne;
    public GameObject exampleTwo;
    public GameObject exampleThree;

    void Start()
    {
        //Sets the name of GameObject One.
        exampleOne.name = "Ben";
        //Sets the name of GameObject Two.
        exampleTwo.name = "Ryan";
        //Sets the name of GameObject Three.
        exampleThree.name = "Oscar";

        //Displays their names in the console.
        Debug.Log("The names of these three objects are " + exampleOne.name + exampleTwo.name + exampleThree.name);
    }
}
```
