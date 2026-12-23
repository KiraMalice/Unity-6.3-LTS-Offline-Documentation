---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color-operator_divide.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color-operator_divide.html"
source_sha256: ddc9a545b0783cd7cb61af5a568eeea81e0e6d66dc78be885cecc06ac99c5422
---

# [Color](Color.md).operator /

## Declaration

```csharp
public static Color operator /(Color a,
float b);
```

### Description

Divides color `a` by the float `b`. Each color component is scaled separately.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color grayColor = Color.white / 2;
    }
}
```
