---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Abs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Abs.html"
source_sha256: bd3ba29d83dd432830befd42e619cc7aa66951999cb8dac1d00b7fba3eb88de7
---

# [Mathf](Mathf.md).Abs

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Abs(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | Real number whose absolute value will be returned. |

### Returns

**float**
Non-negative value of `f`.

### Description

Returns the absolute value of `f`.

For a real number `f`, its absolute value is defined as the non-negative value of `f` without regard to its sign.  
  
Additional resources: [Sign](Mathf.Sign.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints 10
        Debug.Log(Mathf.Abs(-10.0f));
        // Prints 0
        Debug.Log(Mathf.Abs(0.0f));
        // Prints 10
        Debug.Log(Mathf.Abs(10.0f));
    }
}
```

---

## Declaration

```csharp
public static int Abs(int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | Integer number whose absolute value will be returned. |

### Returns

**int**
Non-negative value of `value`.

### Description

Returns the absolute value of `value`.

For an integer number `value`, its absolute value is defined as its non-negative value without regard to its sign.  
  
Additional resources: [Sign](Mathf.Sign.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Prints 10
        Debug.Log(Mathf.Abs(-10));
        // Prints 0
        Debug.Log(Mathf.Abs(0));
        // Prints 10
        Debug.Log(Mathf.Abs(10));
    }
}
```
