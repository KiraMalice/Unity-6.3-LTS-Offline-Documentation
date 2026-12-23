---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Assert.IsNull.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Assert.IsNull.html"
source_sha256: 3e0e0089718fa22696e8461690601ce9586decc7f2f9edb3b07b8a4c0b34e929
---

# [Assert](Assertions.Assert.md).IsNull

## Declaration

```csharp
public static void IsNull(Object value,
string message);
```

## Declaration

```csharp
public static void IsNull(T value);
```

## Declaration

```csharp
public static void IsNull(T value,
string message);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The `Object` or `type` being checked for. |
| message | The string used to describe the [Assert](Assertions.Assert.md). |

### Description

Assert the value is null.

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class AssertionExampleClass : MonoBehaviour
{
    MyClass myClassReference;

    void Update()
    {
        // Make sure the myClassReference reference is never set
        Assert.IsNull(myClassReference);
    }
}

public class MyClass {}
```
