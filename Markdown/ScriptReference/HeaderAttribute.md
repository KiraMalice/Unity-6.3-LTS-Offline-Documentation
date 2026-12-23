---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HeaderAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HeaderAttribute.html"
source_sha256: aa7a59c0ee4519b27fa82483d3090d6b93484e53909191b75b40f5bae47c6637
---

# HeaderAttribute

class in
UnityEngine

/

Inherits from:[PropertyAttribute](PropertyAttribute.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Use this [PropertyAttribute](PropertyAttribute.md) to add a header above some fields in the Inspector.

The header is done using a [DecoratorDrawer](DecoratorDrawer.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    [Header("Health Parameters")]
    public int health = 0;
    public int maxHealth = 100;

    [Header("Shield Parameters")]
    public int shield = 0;
    public int maxShield = 0;
}
```

### Properties

| Property | Description |
| --- | --- |
| [header](HeaderAttribute-header.md) | The header text. |

### Constructors

| Constructor | Description |
| --- | --- |
| [HeaderAttribute](HeaderAttribute-ctor.md) | Add a header above some fields in the Inspector. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
