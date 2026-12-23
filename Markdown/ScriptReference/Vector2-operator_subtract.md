---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2-operator_subtract.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2-operator_subtract.html"
source_sha256: fa11a2f9bbe66914089d9de8b1740c34d82a92f548b4d34955c47136c9cb1ca3
---

# [Vector2](Vector2.md).operator -

## Declaration

```csharp
public static Vector2 operator -(Vector2 a,
Vector2 b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to subtract `b` from. |
| b | The vector to subtract from `a`. |

### Returns

**Vector2**
The difference between the two vectors, returned as a Vector2 struct.

### Description

Subtracts one vector from another.

Subtracts each component of `b` from `a`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Create two vectors.
        Vector2 A = new Vector2(1, 2);
        Vector2 B = new Vector2(3, 2);
        
        // Subtract vector B from vector A.
        Vector2 C = A - B;
        
        // Print the result.
        print(C);
    }
}
```

---

## Declaration

```csharp
public static Vector2 operator -(Vector2 a);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to negate. |

### Returns

**Vector2**
The negative of the vector, returned as a Vector2 struct.

### Description

Negates a vector.

Each component in the vector is negated, to obtain its negative value. The negative of a vector has the same magnitude but opposite direction.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
       // Create a vector.
       Vector2 A = new Vector2(1, 2);
       
       // Find the negative value.
       Vector2 B = - A;
  
       // Print the result.
        print(B + " is the negative of " + A);
    }
}
```
