---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Must.MustExtensions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Must.MustExtensions.html"
source_sha256: 1d32bdf8f6e1ec306347dc09fb67279ed50c83327ee8aad6f4e230d54cdd0d04
---

**Method group is Obsolete**

# MustExtensions

class in
UnityEngine.Assertions.Must

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp
Obsolete
```

### Description

An extension class that serves as a wrapper for the Assert class.

The MustExtension class wraps the Assertion.Assert into a more readable and shorter syntax.

```csharp
using UnityEngine;
using UnityEngine.Assertions;
using UnityEngine.Assertions.Must;

public class ExampleClass : MonoBehaviour
{
    public int health;
    public GameObject go;
    void Update()
    {
        //This assertion
        Assert.AreNotEqual(0, health);
        //can be also written like this
        health.MustNotBeEqual(0);

        //Same with this assertion
        Assert.IsTrue(go.activeInHierarchy);
        //can be also written like this
        go.activeInHierarchy.MustBeTrue();
    }
}
```
