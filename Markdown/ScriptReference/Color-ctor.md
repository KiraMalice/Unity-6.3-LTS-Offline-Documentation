---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color-ctor.html"
source_sha256: 755c57f13f388bcb7f0933ead533b185e428a31d2de27222bfbde68c94bb994b
---

# Color Constructor

## Declaration

```csharp
public Color(float r,
float g,
float b,
float a);
```

### Parameters

| Parameter | Description |
| --- | --- |
| r | Red component. |
| g | Green component. |
| b | Blue component. |
| a | Alpha component. |

### Description

Constructs a new Color with given r,g,b,a components.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color newColor = new Color(0.3f, 0.4f, 0.6f, 0.3f);
    }
}
```

---

## Declaration

```csharp
public Color(float r,
float g,
float b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| r | Red component. |
| g | Green component. |
| b | Blue component. |

### Description

Constructs a new Color with given r,g,b components and sets `a` to 1.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Color newColor = new Color(0.3f, 0.4f, 0.6f);
    }
}
```

Note: If the Color Constructor is called and no r,g,b,a components are given, all r,g,b,a components default to a value of 0.
