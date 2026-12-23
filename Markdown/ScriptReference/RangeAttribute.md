---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RangeAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RangeAttribute.html"
source_sha256: 3849302e95e5cf6c717e74a0b350e38a1d1dc1f2fbbc20ce9204799a84b9bbbe
---

# RangeAttribute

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

Attribute used to make a float or int variable in a script be restricted to a specific range.

When this attribute is used, the float or int will be shown as a slider in the Inspector instead of the default number field.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // This integer will be shown as a slider,
    // with the range of 1 to 6 in the Inspector
    [Range(1, 6)]
    public int integerRange;

    // This float will be shown as a slider,
    // with the range of 0.2f to 0.8f in the Inspector
    [Range(0.2f, 0.8f)]
    public float floatRange;
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [RangeAttribute](RangeAttribute-ctor.md) | Attribute used to make a float or int variable in a script be restricted to a specific range. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
