---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TooltipAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TooltipAttribute.html"
source_sha256: 2b65ce4967d6832b6fe42ecf6ad48c75cc3607f65e5228b16cd42df8e07a4b04
---

# TooltipAttribute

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

Specify a tooltip for a field in the Inspector window.

![](../../StaticFiles/ScriptRefImages/tooltip.png)
  
*Tooltip hovering over the class it was added to.*  
  
In the following script a `Tooltip` is added. This provides information to the user about
the range of values for the `health` variable. The suggested range is provided in the
`TooltipAttribute` string.  
  
Note: Unity will only use Tooltips from Fields when displaying them in the Editor. You can add Tooltips to other areas, such as classes, structs, and properties to work with user created editor extensions, but Unity won't display them in the Editor.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    [Tooltip("Health value between 0 and 100.")]
    int health = 0;
}
```

### Properties

| Property | Description |
| --- | --- |
| [tooltip](TooltipAttribute-tooltip.md) | The tooltip text. |

### Constructors

| Constructor | Description |
| --- | --- |
| [TooltipAttribute](TooltipAttribute-ctor.md) | Specify a tooltip for a field. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
