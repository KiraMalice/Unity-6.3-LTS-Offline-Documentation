---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Min.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Min.html"
source_sha256: bc02755f65099c47a55dda8e961b508ed843c7af2c45abd22c52b3811c657a0a
---

# [Mathf](Mathf.md).Min

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Min(float a,
float b);
```

## Declaration

```csharp
public static float Min(params float[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | First value to compare. |
| b | Second value to compare. |
| values | Array of values to compare. |

### Returns

**float**
Smallest value found between all compared values.

### Description

Returns the minimum of two or more values.

The resulting value will be the input value closest to '-Mathf.Infinity'.  
  
Additional resources: [Max](Mathf.Max.md).

```csharp
using UnityEngine;

public class ScriptExample : MonoBehaviour
{
    void Start()
    {
        // Prints 0
        Debug.Log(Mathf.Min(0, Mathf.Infinity));
        // Prints -Infinity
        Debug.Log(Mathf.Min(0, -Mathf.Infinity));
        // Prints -Infinity
        Debug.Log(Mathf.Min(-Mathf.Infinity, Mathf.Infinity));
        // Prints -1
        Debug.Log(Mathf.Min(0, 1, 5, -1, 8, 10));
    }
}
```

---

## Declaration

```csharp
public static int Min(int a,
int b);
```

## Declaration

```csharp
public static int Min(params int[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | First value to compare. |
| b | Second value to compare. |
| values | Array of values to compare. |

### Returns

**int**
Smallest value found between all compared values.

### Description

Returns the minimum of two or more values.

The resulting value will be the input value closest to 'int.MinValue'.  
  
Additional resources: [Max](Mathf.Max.md).

```csharp
using UnityEngine;

public class ScriptExample : MonoBehaviour
{
    void Start()
    {
        // Prints 0
        Debug.Log(Mathf.Min(0, int.MaxValue));
        // Prints -2147483648
        Debug.Log(Mathf.Min(0, int.MinValue));
        // Prints -2147483648
        Debug.Log(Mathf.Min(int.MinValue, int.MaxValue));
        // Prints -1
        Debug.Log(Mathf.Min(0, 1, 5, -1, 8, 10));
    }
}
```
