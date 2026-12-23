---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Assert.IsFalse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Assert.IsFalse.html"
source_sha256: a9fd1d67402564d04e3052bf93318150a3f9695215ef989180388ef366b1df72
---

# [Assert](Assertions.Assert.md).IsFalse

## Declaration

```csharp
public static void IsFalse(bool condition);
```

## Declaration

```csharp
public static void IsFalse(bool condition,
string message);
```

### Parameters

| Parameter | Description |
| --- | --- |
| condition | `true` or `false`. |
| message | The string used to describe the result of the `Assert`. |

### Description

Return `true` when the condition is false. Otherwise return `false`.

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class AssertionExampleClass : MonoBehaviour
{
    GameObject go;

    void Update()
    {
        // Make sure the Game Object is never in active state
        Assert.IsFalse(go.activeSelf);
    }
}
```
