---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color-operator_multiply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color-operator_multiply.html"
source_sha256: 6bb3489a8b87e5a98be2416c2ff872893905faeb3b3fac9c19de5cb8de7b9545
---

# [Color](Color.md).operator \*

## Declaration

```csharp
public static Color operator *(Color a,
Color b);
```

### Description

Multiplies two colors together. Each component is multiplied separately.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color grayColor = Color.gray * Color.white;
    }
}
```

---

## Declaration

```csharp
public static Color operator *(Color a,
float b);
```

### Description

Multiplies color `a` by the float `b`. Each color component is scaled separately.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color whiteColor = Color.gray * 2;
    }
}
```

---

## Declaration

```csharp
public static Color operator *(float b,
Color a);
```

### Description

Multiplies color `a` by the float `b`. Each color component is scaled separately.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color whiteColor = 2 * Color.gray;
    }
}
```
