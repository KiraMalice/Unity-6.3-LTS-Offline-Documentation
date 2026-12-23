---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Assertions.Assert.IsNotNull.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Assertions.Assert.IsNotNull.html"
source_sha256: dce1c80596cb92fd5b92804027ad7a7cf79886fce4f8089197f3a05adfe79c69
---

# [Assert](Assertions.Assert.md).IsNotNull

## Declaration

```csharp
public static void IsNotNull(Object value,
string message);
```

## Declaration

```csharp
public static void IsNotNull(T value);
```

## Declaration

```csharp
public static void IsNotNull(T value,
string message);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The `Object` or `type` being checked for. |
| message | The string used to describe the [Assert](Assertions.Assert.md). |

### Description

Assert that the value is not null.

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class AssertionExampleClass : MonoBehaviour
{
    MyClass myClassReference;

    void Update()
    {
        // Make sure the myClassReference reference is set
        Assert.IsNotNull(myClassReference);
    }
}

public class MyClass {}
```
