---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3Int-operator_Vector3Int.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3Int-operator_Vector3Int.html"
source_sha256: 9c7d609203ee026394386d17000058bbc8b1b9ee818b0fd2628aaefa4ba70753
---

# [Vector3Int](Vector3Int.md).Vector3

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The Vector3Int to be converted to a Vector3. |

### Returns

**Vector3**
The converted Vector3 result.

### Description

Converts a [Vector3Int](Vector3Int.md) to a [Vector3](Vector3.md).

An implicit conversion operator that converts an input [Vector3Int](Vector3Int.md) value to a [Vector3](Vector3.md). The int components of the input are implicitly converted to floats when creating the result.

```csharp
// Attach this script to a GameObject.
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Vector3Int a = new Vector3Int(4,5,6);
        Debug.Log("Input Vector3Int is: " + a.ToString());

        
        Vector3 result = a;
        Debug.Log("Result Vector3 is: " + result.ToString());
    }
}
```
