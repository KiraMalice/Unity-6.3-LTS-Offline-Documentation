---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object-operator_ne.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object-operator_ne.html"
source_sha256: 7c8b874e189cd5f81863e13686d4b1918c962c522fed1c95b0d348cebb9d45c0
---

# [Object](Object.md).operator !=

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
public static bool operator !=(Object x,
Object y);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | The first object to compare. |
| y | The object to compare the first object to. |

### Description

Compares if two objects refer to a different object.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Transform target;
    void Update()
    {
        // the target object does not refer to the same object as our transform
        if (target != transform)
        {
            print("Another object");
        }
    }
}
```
