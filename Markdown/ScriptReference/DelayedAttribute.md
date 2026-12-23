---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/DelayedAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/DelayedAttribute.html"
source_sha256: 25bb4f24c5ad0b0d74e1c93dc86e95f4ec21ef078e939c69cad82d0ba1bdceb4
---

# DelayedAttribute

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

Delays the update of a variable's value.

When this attribute is used, the field only returns a new value after the user presses Enter or shifts focus away from the field.

- IMGUI Inspector: Supports `float`, `int`, and `string` types.
- UI Toolkit Inspector: Supports `float`, `int`, `string`, `Vector`, and `Rect` types.

```csharp
using UnityEngine;

public class DelayedExample : MonoBehaviour
{
    [Delayed]
    public float myDelayedFloat;
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [DelayedAttribute](DelayedAttribute-ctor.md) | Create a new DelayedAttribute. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
