---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object-operator_Object.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object-operator_Object.html"
source_sha256: d8e6742c44857759d7197b03f4dbe2b88cf2a6899f6b5f7bbbb3d77f27c56e23
---

# [Object](Object.md).bool

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp

```

### Description

Determines whether the object exists.

The three examples below give the same result.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // check if there is a rigidbody attached to this transform
    void Start()
    {
        if (GetComponent<Rigidbody>() == true)
        {
            Debug.Log("Rigidbody attached to this transform");
        }
    }
}
```

...is the same as this...

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // check if there is a rigidbody attached to this transform
    void Start()
    {
        if (GetComponent<Rigidbody>())
        {
            Debug.Log("Rigidbody attached to this transform");
        }
    }
}
```

...which is also the same as this...

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // check if there is a rigidbody attached to this transform
    void Start()
    {
        if (GetComponent<Rigidbody>() != null)
        {
            Debug.Log("Rigidbody attached to this transform");
        }
    }
}
```
