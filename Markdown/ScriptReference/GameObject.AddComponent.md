---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.AddComponent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.AddComponent.html"
source_sha256: afa96df7f822db99d5a80379737b5f225e5bc9ad1b23a67162fe2c64d5580ecb
---

# [GameObject](GameObject.md).AddComponent

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public Component AddComponent(Type componentType);
```

### Description

Adds a component of the specified type to the GameObject.

There is no corresponding method for removing a component from a GameObject. To remove a component, use
[Object.Destroy](Object.Destroy.md).

```csharp
using UnityEngine;
using System.Collections;

public class AddComponentExample : MonoBehaviour
{
    void Start()
    {
        SphereCollider sc = gameObject.AddComponent(typeof(SphereCollider)) as SphereCollider;
    }
}
```

Additional resources: [Component](Component.md), [Object.Destroy](Object.Destroy.md)

---

## Declaration

```csharp
public T AddComponent();
```

### Description

Generic version of this method.

```csharp
using UnityEngine;
using System.Collections;

public class AddComponentExample : MonoBehaviour
{
    void Start()
    {
        SphereCollider sc = gameObject.AddComponent<SphereCollider>();
    }
}
```

Additional resources: [Component](Component.md), [Object.Destroy](Object.Destroy.md)

---

## Declaration

```csharp
Obsolete 


public Component AddComponent(string className);
```

### Description

Adds a component of the specified class name to the GameObject.

Deprecated: Use AddComponent(Type) or the generic version of this method instead.
