---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Assert.IsTrue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Assert.IsTrue.html"
source_sha256: 2e9fb853365440acea23107aa3c8f9198c0a2dda48970b10fe14e2bc1bb8e400
---

# [Assert](Assertions.Assert.md).IsTrue

## Declaration

```csharp
public static void IsTrue(bool condition);
```

## Declaration

```csharp
public static void IsTrue(bool condition,
string message);
```

### Parameters

| Parameter | Description |
| --- | --- |
| message | The string used to describe the [Assert](Assertions.Assert.md). |
| condition | `true` or `false`. |

### Description

Asserts that the condition is true.

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class AssertionExampleClass : MonoBehaviour
{
    int i = 0;

    void Update()
    {
        // announce if i is larger than zero
        Assert.IsTrue(i > 0);

        // announce if i is zero
        Assert.IsFalse(i == 0);
    }
}
```
