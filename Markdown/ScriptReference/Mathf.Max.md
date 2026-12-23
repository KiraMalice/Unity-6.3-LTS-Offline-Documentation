---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Max.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Max.html"
source_sha256: cd4ba37c974cbcec3dafcd668a6ef875c8ba1df6fe9cbba573771ba11044c4e5
---

# [Mathf](Mathf.md).Max

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Max(float a,
float b);
```

## Declaration

```csharp
public static float Max(params float[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | First value to compare. |
| b | Second value to compare. |
| values | Array of values to compare. |

### Returns

**float**
Greatest value found between all compared values.

### Description

Returns the maximum of two or more values.

The resulting value will be the input value closest to 'Mathf.Infinity'.  
  
Additional resources: [Min](Mathf.Min.md).

```csharp
using UnityEngine;

public class ScriptExample : MonoBehaviour
{
    void Start()
    {
        // Prints Infinity
        Debug.Log(Mathf.Max(0, Mathf.Infinity));
        // Prints 0
        Debug.Log(Mathf.Max(0, -Mathf.Infinity));
        // Prints Infinity
        Debug.Log(Mathf.Max(-Mathf.Infinity, Mathf.Infinity));
        // Prints 10
        Debug.Log(Mathf.Max(0, 1, 5, -1, 8, 10));
    }
}
```

---

## Declaration

```csharp
public static int Max(int a,
int b);
```

## Declaration

```csharp
public static int Max(params int[] values);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | First value to compare. |
| b | Second value to compare. |
| values | Array of values to compare. |

### Returns

**int**
Greatest value found between all compared values.

### Description

Returns the maximum of two or more values.

The resulting value will be the input value closest to 'int.MaxValue'.  
  
Additional resources: [Min](Mathf.Min.md).

```csharp
using UnityEngine;

public class ScriptExample : MonoBehaviour
{
    void Start()
    {
        // Prints 2147483647
        Debug.Log(Mathf.Max(0, int.MaxValue));
        // Prints 0
        Debug.Log(Mathf.Max(0, int.MinValue));
        // Prints 2147483647
        Debug.Log(Mathf.Max(int.MinValue, int.MaxValue));
        // Prints 10
        Debug.Log(Mathf.Max(0, 1, 5, -1, 8, 10));
    }
}
```
