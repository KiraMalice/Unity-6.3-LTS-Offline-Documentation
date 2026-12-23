---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NonReorderableAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NonReorderableAttribute.html"
source_sha256: d2c8e89976dc6f51d990e880e7dfc641d42eb7fbcadd9496b314c1c42ded20ee
---

# NonReorderableAttribute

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

Disables reordering of an array or list in the Inspector window.

By default, array or list script variables are presented with a UI control that allows array element reordering via drag handles to the left of element content. You can use [NonReorderable] attribute on a script array or list variable to disable this. When reordering is disabled, the Inspector shows arrays or lists with a simple UI control that has an array size followed by array elements.

```csharp
using UnityEngine;

public class NonReorderableAttributeTest : MonoBehaviour
{
    [NonReorderable]
    public int[] array;
}
```

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
