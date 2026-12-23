---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextAreaAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextAreaAttribute.html"
source_sha256: 9b65f0f49ca5a447ce6f0e71ee12c16088872e759daf88541e840c54e6f05e64
---

# TextAreaAttribute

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

Attribute to make a string be edited with a height-flexible and scrollable text area.

You can specify the minimum and maximum lines for the TextArea, and the field will expand according to the size of the text. A scrollbar will appear if the text is bigger than the area available.  
  
**Note:** The maximum lines refers to the maximum size of the TextArea. There is no maximum to the number of lines entered by the user.  
  
![](../../StaticFiles/ScriptRefImages/TextAreaAttribute.png)  
*Text Area in Inspector.*

```csharp
using UnityEngine;

public class NewMonoBehaviourScript : MonoBehaviour
{
    [TextAreaAttribute(2, 10)]
    public string MyTextArea;
}
```

### Properties

| Property | Description |
| --- | --- |
| [maxLines](TextAreaAttribute-maxLines.md) | The maximum amount of lines the text area can show before it starts using a scrollbar. |
| [minLines](TextAreaAttribute-minLines.md) | The minimum amount of lines the text area will use. |

### Constructors

| Constructor | Description |
| --- | --- |
| [TextAreaAttribute](TextAreaAttribute-ctor.md) | Attribute to make a string be edited with a height-flexible and scrollable text area. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [applyToCollection](PropertyAttribute-applyToCollection.md) | Makes attribute affect collections instead of their items. |
| [order](PropertyAttribute-order.md) | Optional field to specify the order that multiple DecorationDrawers should be drawn in. |
