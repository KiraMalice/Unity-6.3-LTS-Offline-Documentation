---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlSerializedData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlSerializedData.html"
source_sha256: 9fc1dbf2417aa97cbf4ea59f70f025b19c567fec9d198177075bdf87d5b081d1
---

# UxmlSerializedData

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Generates an instance of the declaring element when the [UxmlElementAttribute](UIElements.UxmlElementAttribute.md) is used in a custom control.

### Public Methods

| Method | Description |
| --- | --- |
| [CreateInstance](UIElements.UxmlSerializedData.CreateInstance.md) | Returns an instance of the declaring element. |
| [Deserialize](UIElements.UxmlSerializedData.Deserialize.md) | Applies serialized field values to a compatible visual element. |

### Static Methods

| Method | Description |
| --- | --- |
| [Register](UIElements.UxmlSerializedData.Register.md) | This is used by the code generator when a custom control is using the UxmlElementAttribute. You should not need to call it. |
| [ShouldWriteAttributeValue](UIElements.UxmlSerializedData.ShouldWriteAttributeValue.md) | Determines if an attribute should be applied during Deserialize. |
