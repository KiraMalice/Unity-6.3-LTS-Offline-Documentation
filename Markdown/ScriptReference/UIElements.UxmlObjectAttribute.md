---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlObjectAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlObjectAttribute.html"
source_sha256: 797a8ce6912be0b46f0e4fa37ff590d0163b8fddebff1d46ee314055e0b48c40
---

# UxmlObjectAttribute

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Declares that a class can be instantiated from UXML and contain UXML attributes.
The UxmlSerializedData includes a generated [UxmlSerializedData.CreateInstance](UIElements.UxmlSerializedData.CreateInstance.md) method that uses the default constructor. You can use the [UxmlCreateInstanceMethodAttribute](UIElements.UxmlCreateInstanceMethodAttribute.md) to replace the default behaviour and provide your own creation method.

A UXML object is a class that can be instantiated from UXML and contain UXML attributes.
By utilizing the [UxmlObjectReferenceAttribute](UIElements.UxmlObjectReferenceAttribute.md) attribute, you can use a UXML object to associate complex data with a field, surpassing the capabilities of a single [UxmlAttributeAttribute](UIElements.UxmlAttributeAttribute.md).
