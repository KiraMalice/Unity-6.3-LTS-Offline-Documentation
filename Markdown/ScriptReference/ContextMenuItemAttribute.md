---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContextMenuItemAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContextMenuItemAttribute.html"
source_sha256: 3750f1d5d9fd6f4a166bd1d508b1d1054281fe93db37c0a6804a23e53d65ed0e
---

# ContextMenuItemAttribute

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

Use this attribute to add a context menu to a field that calls a named method.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    [ContextMenuItem("Reset", "ResetBiography")]
    [Multiline(8)]
    [SerializeField] 
    string playerBiography = "";

    void ResetBiography()
    {
        playerBiography = "";
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [function](ContextMenuItemAttribute-function.md) | The name of the function that should be called. |
| [name](ContextMenuItemAttribute-name.md) | The name of the context menu item. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ContextMenuItemAttribute](ContextMenuItemAttribute-ctor.md) | Use this attribute to add a context menu to a field that calls a named method. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
