---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SpaceAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SpaceAttribute.html"
source_sha256: 918cac44387292247624e366541fabaeb886137e056863e27a7d6c744a2bc18c
---

# SpaceAttribute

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

Use this [PropertyAttribute](PropertyAttribute.md) to add some spacing in the Inspector.

The spacing is done using a [DecoratorDrawer](DecoratorDrawer.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    int health = 0;
    int maxHealth = 100;

    [Space(10)] // 10 pixels of spacing here.

    int shield = 0;
    int maxShield = 0;
}
```

### Properties

| Property | Description |
| --- | --- |
| [height](SpaceAttribute-height.md) | The spacing in pixels. |

### Constructors

| Constructor | Description |
| --- | --- |
| [SpaceAttribute](SpaceAttribute-ctor.md) | Use this DecoratorDrawer to add some spacing in the Inspector. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
